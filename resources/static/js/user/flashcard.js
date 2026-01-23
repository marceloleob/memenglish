$(document).ready(function () {
    // globals
    let currentCardId = null;
    let isFlipped = false;
    let stats = { unknown: 0, review: 0, know: 0 };
    let totalCardsShown = 0;
    let maxCardsShow = parseInt($('#totalCards').html());

    // Toggles the 'flip' class
    $('#flashcardContainer').on('click', function () {
        $('#flashcardContainer').toggleClass('flipped');
        isFlipped = !isFlipped;
    });

    // Render a word in the interface
    function renderCard(cardData) {
        if (!cardData || !cardData.word) {
            // If the server returns null (end of session)
            showCompletion();
            return;
        }

        currentCardId = cardData.id;
        totalCardsShown++;

        // Front Side
        $('#wordFront').text(cardData.word);

        // Back Side
        $('#wordBack').text(cardData.word);

        // Update the level badge.
        if (cardData.level) {
            $('.badge-review').text(cardData.level + ' - Level');
        }

        // Definition
        let definitionHTML = cardData.translation;
        $('#definition').html(`${definitionHTML}`);

        // Example
        if (cardData.example) {
            $('#example').text(`"${cardData.example}"`);
        } else {
             // Clear the field or insert a placeholder if there is no example.
             $('#example').text("No example provided");
        }

        // Update the progress bar
        $('#currentCard').text(totalCardsShown);
        // Calculate the percentage of progress.
        const progressPercent = (totalCardsShown / maxCardsShow) * 100;
        // Show the progress
        $('#sessionProgress').css('width', `${Math.min(100, progressPercent)}%`);

        // Reseta o flip
        $('#flashcardContainer').removeClass('flipped');
        isFlipped = false;
    }

    // Fetch the next card via AJAX.
    function fetchNextCard() {
        // The game ends
        if (totalCardsShown >= maxCardsShow) {
            showCompletion()
            return false;
        }

        $.ajax({
            url: '/flashcard/next',
            method: 'GET',
            success: function (response) {
                renderCard(response.word);
            },
            error: function (xhr, status, error) {
                console.error("Error fetching next card:", error);
                // Error message
                alert("Error fetching next card!");
                showCompletion();
            }
        });
    }

    // Save the user's answer
    window.handleResponse = function (status) {
        // Data to send to the server
        const formData = {
            word_id: currentCardId,
            status: status // {'know', 'unknown', 'review'}
        };

        $.ajax({
            url: '/flashcard/save',
            method: 'POST',
            data: formData,
            success: function (response) {
                if (response.success) {
                    // Update the statistics on the frontend.
                    stats[status]++;
                    $('#unknownCount').text(stats.unknown);
                    $('#reviewCount').text(stats.review);
                    $('#knowCount').text(stats.know);

                    // Go to the next word
                    fetchNextCard();
                } else {
                    alert('Error saving progress: ' + response.error);
                }
            },
            error: function (xhr, status, error) {
                alert('Network error while saving the response. Please try again.');
            }
        });
    }

    // Completion Page
    function showCompletion() {
        // Hide game
        $('.container-flashcard').hide();
        // Set values
        $('#statsKnow').text(stats.know);
        $('#statsReview').text(stats.review);
        $('#statsUnknown').text(stats.unknown);
        // Show Finish page
        $('.container-flashcard-session-complete').show();
    }

    // Render first card
    fetchNextCard();
});
