$(document).ready(function () {
    // Reset all filters
    function resetFilters() {
        $("#level").val('');
        $("#status").val('');
        $("#order_by").val('');
        $("#per_page").val('');
    }
});

// Open word details
function viewWord(word) {
    const wordModal = $('#wordDetailModal');
    const loading = $('#loadingSpinner');
    const detailContainer = $('#detailsContainer');

    // Clears previous content and shows spinner
    detailContainer.hide();
    loading.show();
    wordModal.modal('show');

    $.ajax({
        url: '/words/detail/' + word,
        method: 'GET',
        dataType: 'json',
        success: function(data) {
            loading.hide();
            detailContainer.show();

            const wordData = data.word_data;
            const apiData = data.api_data;

            // --------------------------------
            // DATA FROM DATABASE - TABLE words
            $('#wordTitle').text(wordData.word);
            $('#wordTranslation').text(wordData.translation);

            const levelBadge = $('#wordLevel');
            levelBadge.text(wordData.level);
            levelBadge.attr('style', `background: var(${wordData.level_bg_badge}); color: var(${wordData.level_badge}); font-size: 1rem;`);

            $('#wordExample p').text(wordData.example || "No example sentence provided.");
            // --------------------------------

            // Create link to YouGlish
            const youglishWord = wordData.word.toLowerCase().replace(/\s/g, '-');
            const youglishUrl = `https://youglish.com/pronounce/${youglishWord}/english/us`;

            $('#youglishLink').attr('href', youglishUrl);

            // --------------------------------
            // DATA FROM EXTERNAL API YOUGLISH
            const apiContainer = $('#apiDataContainer');
            apiContainer.empty();

            if (apiData.error || apiData.title) {
                // Error "No Definitions Found"
                apiContainer.html(`<div class="alert alert-warning small"><i class="fas fa-info-circle me-1"></i> Could not fetch detailed dictionary data for this word.</div>`);
            } else if (apiData.length > 0) {
                // Sucesso: Monta a estrutura da definição
                const phonetics = apiData[0].phonetics.map(p => p.text).join(' | ');
                apiContainer.append(`<p class="small text-secondary mb-3"><strong>Phonetics:</strong> ${phonetics || 'N/A'}</p>`);

                apiData[0].meanings.forEach(meaning => {
                    apiContainer.append(`
                        <h6 class="fw-semibold mt-3" style="color: var(--text-dark)">Part of Speech: ${meaning.partOfSpeech}</h6>
                        <ul class="list-unstyled small">
                            ${meaning.definitions.slice(0, 3).map(def => `
                                <li class="mb-2">
                                    <i class="fas fa-arrow-right me-2 text-success"></i> ${def.definition}
                                </li>
                            `).join('')}
                        </ul>
                    `);
                });
            } else {
                apiContainer.html(`<p class="text-muted small">No rich dictionary data available.</p>`);
            }
            // --------------------------------
        },
        error: function(xhr, status, error) {
            loading.hide();
            detailContainer.show();
            // Mostra uma mensagem de erro genérica no modal
            $('#apiDataContainer').html(`<div class="alert alert-danger small"><i class="fas fa-exclamation-circle me-1"></i> An error occurred while loading word details.</div>`);
        }
    });
}
