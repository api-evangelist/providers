---
access_model:
  confidence: high
  label: Free / Open Source
  onboarding: unknown
  pricing: free
  public: true
  source:
  - https://wger.readthedocs.io/en/latest/api/api.html
  - https://wger.de/api/v2/schema
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The check-language API from Wger — 1 operation(s) for check-language.
  name: Wger Check Language API
  phrasing_intents:
  - id: check_language_create
    intent: Check the language of a string
    question: How do I detect the language of a text string?
  phrasing_ops: 1
  slug: wger-check-language-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The check-permission API from Wger — 1 operation(s) for check-permission.
  name: Wger Check Permission API
  phrasing_intents:
  - id: check_permission_retrieve
    intent: Check whether I have a Django permission
    question: Does the current user have a particular Django permission?
  phrasing_ops: 1
  slug: wger-check-permission-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The day API from Wger — 2 operation(s) for day.
  name: Wger Day API
  phrasing_intents:
  - id: day_list
    intent: List days in a routine
    question: Which days are in a particular routine?
  - id: day_create
    intent: Add a day to a routine
    question: How do I add a new day to a workout routine?
  - id: day_retrieve
    intent: Get a routine day
    question: What type and order does a specific routine day have?
  - id: day_update
    intent: Replace a routine day
    question: How do I overwrite a routine day's type and config?
  - id: day_partial_update
    intent: Change some fields of a routine day
    question: Can I make a routine day a rest day without resending the whole object?
  - id: day_destroy
    intent: Delete a routine day
    question: How do I remove a day from a routine?
  phrasing_ops: 6
  slug: wger-day-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The deletion-log API from Wger — 2 operation(s) for deletion-log.
  name: Wger Deletion Log API
  phrasing_intents:
  - id: deletion_log_list
    intent: List objects deleted on wger
    question: Which exercises or images were deleted on my wger instance?
  - id: deletion_log_retrieve
    intent: Get one deleted object record
    question: What was the reason an exercise was deleted on wger?
  phrasing_ops: 2
  slug: wger-deletion-log-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The equipment API from Wger — 2 operation(s) for equipment.
  name: Wger Equipment API
  phrasing_intents:
  - id: equipment_list
    intent: List exercise equipment
    question: What exercise equipment is available in wger?
  - id: equipment_retrieve
    intent: Get an exercise equipment item
    question: What does a specific piece of equipment look like?
  phrasing_ops: 2
  slug: wger-equipment-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The exercise database. Related objects are referenced by ID. This is the writable endpoint of the two exercise representations.
  name: Wger Exercise API
  phrasing_intents:
  - id: exercise_list
    intent: List exercises
    question: Which exercises work a particular muscle?
  - id: exercise_create
    intent: Add an exercise
    question: How do I add a new exercise to my workout library?
  - id: exercise_retrieve
    intent: Get an exercise
    question: What muscles and equipment does a specific exercise target?
  - id: exercise_update
    intent: Replace an exercise
    question: How do I overwrite an exercise's category and equipment?
  - id: exercise_partial_update
    intent: Edit an exercise
    question: Can I change just the equipment on an exercise?
  - id: exercise_destroy
    intent: Delete an exercise
    question: How do I remove an exercise from my library?
  phrasing_ops: 6
  slug: wger-exercise-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The exercise-submission API from Wger — 1 operation(s) for exercise-submission.
  name: Wger Exercise Submission API
  phrasing_intents:
  - id: exercise_submission_create
    intent: Submit a new exercise
    question: How do I add a new exercise to the wger database?
  phrasing_ops: 1
  slug: wger-exercise-submission-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The exercise-translation API from Wger — 2 operation(s) for exercise-translation.
  name: Wger Exercise Translation API
  phrasing_intents:
  - id: exercise_translation_list
    intent: List exercise translations
    question: How do I translate an exercise name into another language?
  - id: exercise_translation_create
    intent: Translate an exercise
    question: How do I add a translated name for an exercise?
  - id: exercise_translation_retrieve
    intent: Get an exercise translation
    question: What language and name does a particular exercise translation use?
  - id: exercise_translation_update
    intent: Replace an exercise translation
    question: How do I overwrite an existing exercise translation?
  - id: exercise_translation_partial_update
    intent: Edit part of an exercise translation
    question: Can I change just the name of an exercise translation?
  - id: exercise_translation_destroy
    intent: Delete an exercise translation
    question: How do I remove a translation of an exercise?
  phrasing_ops: 6
  slug: wger-exercise-translation-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The exercisealias API from Wger — 2 operation(s) for exercisealias.
  name: Wger Exercisealias API
  phrasing_intents:
  - id: exercisealias_list
    intent: List exercise aliases
    question: Which exercise aliases exist in my workout tracker?
  - id: exercisealias_create
    intent: Create an exercise alias
    question: How do I add a new alias for an exercise?
  - id: exercisealias_retrieve
    intent: Get an exercise alias
    question: What does a specific exercise alias translate to?
  - id: exercisealias_update
    intent: Replace an exercise alias
    question: How do I overwrite an exercise alias completely?
  - id: exercisealias_partial_update
    intent: Change part of an exercise alias
    question: Can I change just the translation of an exercise alias?
  - id: exercisealias_destroy
    intent: Delete an exercise alias
    question: How do I remove an exercise alias?
  phrasing_ops: 6
  slug: wger-exercisealias-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The exercisecategory API from Wger — 2 operation(s) for exercisecategory.
  name: Wger Exercisecategory API
  phrasing_intents:
  - id: exercisecategory_list
    intent: List exercise categories
    question: What exercise categories are available for my workouts?
  - id: exercisecategory_retrieve
    intent: Get an exercise category
    question: What exercises belong to a given category?
  phrasing_ops: 2
  slug: wger-exercisecategory-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The exercisecomment API from Wger — 2 operation(s) for exercisecomment.
  name: Wger Exercisecomment API
  phrasing_intents:
  - id: exercisecomment_list
    intent: List exercise comments
    question: What tips have other users left on how to do an exercise?
  - id: exercisecomment_create
    intent: Add an exercise comment
    question: How do I add a tip on how to do an exercise?
  - id: exercisecomment_retrieve
    intent: Get an exercise comment
    question: What does a specific exercise comment say?
  - id: exercisecomment_update
    intent: Replace an exercise comment
    question: How do I overwrite an exercise comment entirely?
  - id: exercisecomment_partial_update
    intent: Edit part of an exercise comment
    question: Can I change just the translation of an exercise comment?
  - id: exercisecomment_destroy
    intent: Delete an exercise comment
    question: How do I remove an exercise comment?
  phrasing_ops: 6
  slug: wger-exercisecomment-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The exerciseimage API from Wger — 3 operation(s) for exerciseimage.
  name: Wger Exerciseimage API
  phrasing_intents:
  - id: exerciseimage_list
    intent: List exercise images
    question: Which images are available for a particular exercise?
  - id: exerciseimage_create
    intent: Upload an exercise image
    question: How do I add a picture of an exercise to wger?
  - id: exerciseimage_retrieve
    intent: Get an exercise image
    question: What license and style does a specific exercise image have?
  - id: exerciseimage_update
    intent: Replace an exercise image
    question: How do I replace an exercise image with a new file?
  - id: exerciseimage_partial_update
    intent: Change an exercise image
    question: Can I change just the license on an exercise image?
  - id: exerciseimage_destroy
    intent: Delete an exercise image
    question: How do I remove an exercise image?
  - id: exerciseimage_thumbnails_retrieve
    intent: Get thumbnails of an exercise image
    question: Can I get smaller versions of an exercise image?
  phrasing_ops: 7
  slug: wger-exerciseimage-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: 'The same exercises read-only, with categories, muscles, equipment, images, videos and translations expanded inline. Meant for external tools and integrations: one request returns everything, with no I'
  name: Wger Exerciseinfo API
  phrasing_intents:
  - id: exerciseinfo_list
    intent: List exercises
    question: What exercises work a particular muscle group?
  - id: exerciseinfo_retrieve
    intent: Get an exercise's details
    question: What muscles does a given exercise work?
  phrasing_ops: 2
  slug: wger-exerciseinfo-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The gallery API from Wger — 2 operation(s) for gallery.
  name: Wger Gallery API
  phrasing_intents:
  - id: gallery_list
    intent: List images in the gallery
    question: Which images are in the workout photo gallery?
  - id: gallery_create
    intent: Add an image to the gallery
    question: How do I upload a workout photo to the gallery?
  - id: gallery_retrieve
    intent: Get a gallery image
    question: What date and description does a specific gallery image have?
  - id: gallery_update
    intent: Replace a gallery image
    question: How do I replace an existing gallery image with a new one?
  - id: gallery_partial_update
    intent: Edit a gallery image's description
    question: Can I change just the description of a gallery image?
  - id: gallery_destroy
    intent: Delete a gallery image
    question: How do I remove an image from the gallery?
  phrasing_ops: 6
  slug: wger-gallery-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Nutritional information per ingredient, referencing related objects by ID. Read-only and rate limited.
  name: Wger Ingredient API
  phrasing_intents:
  - id: ingredient_list
    intent: List food ingredients
    question: Which ingredients have a Nutri-Score of A or B?
  - id: ingredient_retrieve
    intent: Get an ingredient
    question: What are the nutritional values of a specific ingredient?
  - id: ingredient_get_values_retrieve
    intent: Calculate nutritional values for an amount
    question: How many calories does 100 grams of an ingredient contain?
  phrasing_ops: 3
  slug: wger-ingredient-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The ingredient-image API from Wger — 2 operation(s) for ingredient-image.
  name: Wger Ingredient Image API
  phrasing_intents:
  - id: ingredient_image_list
    intent: List ingredient images
    question: Which images are available for a given ingredient?
  - id: ingredient_image_retrieve
    intent: Get an ingredient image
    question: How do I fetch one image of an ingredient?
  phrasing_ops: 2
  slug: wger-ingredient-image-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The same data as ingredientinfo, but cursor paginated for mirroring the whole catalogue. No `count`, and only `next`/`previous` rather than arbitrary offsets. Combine with the `last_update__gt` filter
  name: Wger Ingredient Sync API
  phrasing_intents:
  - id: ingredient_sync_list
    intent: Sync the ingredient catalogue
    question: How do I sync the ingredient catalogue from wger into my local instance?
  - id: ingredient_sync_retrieve
    intent: Sync one ingredient from the catalogue
    question: How do I fetch a single ingredient for syncing the wger catalogue?
  phrasing_ops: 2
  slug: wger-ingredient-sync-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: 'The same ingredients read-only, with language, license, image and weight units expanded inline. Meant for external tools and integrations: one request returns everything, with no IDs left to resolve.'
  name: Wger Ingredientinfo API
  phrasing_intents:
  - id: ingredientinfo_list
    intent: List food ingredients
    question: Which ingredients have a given Nutri-Score grade?
  - id: ingredientinfo_retrieve
    intent: Get an ingredient's info
    question: What are the details of a specific ingredient?
  - id: ingredientinfo_get_values_retrieve
    intent: Calculate nutrition for an amount of an ingredient
    question: How many calories does a serving of an ingredient contain?
  phrasing_ops: 3
  slug: wger-ingredientinfo-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The ingredientweightunit API from Wger — 2 operation(s) for ingredientweightunit.
  name: Wger Ingredientweightunit API
  phrasing_intents:
  - id: ingredientweightunit_list
    intent: List ingredient weight units
    question: What units can I weigh ingredients in, like grams or ounces?
  - id: ingredientweightunit_retrieve
    intent: Get an ingredient weight unit
    question: How do I look up one ingredient weight unit by id?
  phrasing_ops: 2
  slug: wger-ingredientweightunit-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The issue-refresh-token API from Wger — 1 operation(s) for issue-refresh-token.
  name: Wger Issue Refresh Token API
  phrasing_intents:
  - id: issue_refresh_token_create
    intent: Issue a refresh token for the mobile app
    question: How does the mobile app get a refresh token after switching to JWT?
  phrasing_ops: 1
  slug: wger-issue-refresh-token-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The language API from Wger — 2 operation(s) for language.
  name: Wger Language API
  phrasing_intents:
  - id: language_list
    intent: List application languages
    question: Which languages are available in the wger application?
  - id: language_retrieve
    intent: Get an application language
    question: What are the details of a specific language?
  phrasing_ops: 2
  slug: wger-language-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The license API from Wger — 2 operation(s) for license.
  name: Wger License API
  phrasing_intents:
  - id: license_list
    intent: List software licenses
    question: Which licenses are available for workout software?
  - id: license_retrieve
    intent: Get a license by ID
    question: What are the details of a specific license?
  phrasing_ops: 2
  slug: wger-license-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Upper limit for the repetitions of a set, per iteration.
  name: Wger Max Repetitions Config API
  phrasing_intents:
  - id: max_repetitions_config_list
    intent: List max reps configuration entries
    question: What max reps configuration entries are set up for a slot?
  - id: max_repetitions_config_create
    intent: Create a max reps configuration entry
    question: How do I set a maximum number of repetitions for a slot?
  - id: max_repetitions_config_retrieve
    intent: Get a max reps configuration entry
    question: What value is configured for a max reps config entry?
  - id: max_repetitions_config_update
    intent: Replace a max reps configuration entry
    question: How do I overwrite a max reps config entry completely?
  - id: max_repetitions_config_partial_update
    intent: Change fields on a max reps config
    question: Can I change just the value on a max reps config without resending everything?
  - id: max_repetitions_config_destroy
    intent: Delete a max reps configuration entry
    question: How do I remove a max reps config entry?
  phrasing_ops: 6
  slug: wger-max-repetitions-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Upper limit for the rest between sets, per iteration.
  name: Wger Max Rest Config API
  phrasing_intents:
  - id: max_rest_config_list
    intent: List max rest config entries
    question: What max rest config entries exist for a workout slot?
  - id: max_rest_config_create
    intent: Create a max rest config entry
    question: How do I set a maximum rest time for a workout slot?
  - id: max_rest_config_retrieve
    intent: Get a max rest config entry
    question: What max rest value is configured for a specific entry?
  - id: max_rest_config_update
    intent: Replace a max rest config entry
    question: How do I overwrite a max rest config entry with new values?
  - id: max_rest_config_partial_update
    intent: Change fields on a max rest config
    question: Can I change just the max rest value on an existing config?
  - id: max_rest_config_destroy
    intent: Delete a max rest config entry
    question: How do I remove a max rest config entry?
  phrasing_ops: 6
  slug: wger-max-rest-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Upper limit for the reps in reserve of a set, per iteration.
  name: Wger Max Rir Config API
  phrasing_intents:
  - id: max_rir_config_list
    intent: List max RIR config entries
    question: What max RIR config entries are set up for my workout?
  - id: max_rir_config_create
    intent: Create a max RIR config entry
    question: How do I set a maximum RIR config for a workout slot?
  - id: max_rir_config_retrieve
    intent: Get a max RIR config entry
    question: What value and iteration does one max RIR config entry have?
  - id: max_rir_config_update
    intent: Replace a max RIR config entry
    question: How do I overwrite a max RIR config entry entirely?
  - id: max_rir_config_partial_update
    intent: Change part of a max RIR config
    question: Can I change just the value of a max RIR config without resending everything?
  - id: max_rir_config_destroy
    intent: Delete a max RIR config entry
    question: How do I remove a max RIR config entry?
  phrasing_ops: 6
  slug: wger-max-rir-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Upper limit for the number of sets, per iteration.
  name: Wger Max Sets Config API
  phrasing_intents:
  - id: max_sets_config_list
    intent: List max sets configurations
    question: What max sets configurations are set up for my workout routines?
  - id: max_sets_config_create
    intent: Create a max sets configuration
    question: How do I set a maximum number of sets for an exercise slot?
  - id: max_sets_config_retrieve
    intent: Get a max sets configuration
    question: What max sets value is configured for a given slot?
  - id: max_sets_config_update
    intent: Replace a max sets configuration
    question: How do I overwrite an existing max sets configuration?
  - id: max_sets_config_partial_update
    intent: Change part of a max sets configuration
    question: Can I change just the value of an existing max sets config?
  - id: max_sets_config_destroy
    intent: Delete a max sets configuration
    question: How do I remove a max sets configuration?
  phrasing_ops: 6
  slug: wger-max-sets-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Upper limit for the weight of a set, per iteration.
  name: Wger Max Weight Config API
  phrasing_intents:
  - id: max_weight_config_list
    intent: List max weight settings
    question: What max weight settings are configured for my workout?
  - id: max_weight_config_create
    intent: Create a max weight setting
    question: How do I set a maximum weight for a slot entry?
  - id: max_weight_config_retrieve
    intent: Get a max weight setting
    question: What value is set for a specific max weight config?
  - id: max_weight_config_update
    intent: Replace a max weight setting
    question: How do I overwrite an existing max weight setting?
  - id: max_weight_config_partial_update
    intent: Change part of a max weight setting
    question: Can I change just the value of an existing max weight setting?
  - id: max_weight_config_destroy
    intent: Delete a max weight setting
    question: How do I remove a maximum weight setting?
  phrasing_ops: 6
  slug: wger-max-weight-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The meal API from Wger — 3 operation(s) for meal.
  name: Wger Meal API
  phrasing_intents:
  - id: meal_list
    intent: List meals in a workout plan
    question: What meals are on my workout plan?
  - id: meal_create
    intent: Add a meal to a workout plan
    question: How do I add a breakfast to my workout plan?
  - id: meal_retrieve
    intent: Get a meal
    question: What time and name does a given meal have?
  - id: meal_update
    intent: Replace a meal on a plan
    question: How do I overwrite a meal's time and name?
  - id: meal_partial_update
    intent: Change a meal's time or name
    question: Can I change just the time of an existing meal?
  - id: meal_destroy
    intent: Delete a meal
    question: How do I remove a meal from my workout plan?
  - id: meal_nutritional_values_retrieve
    intent: Get a meal's nutritional values
    question: How many calories and protein does a meal have?
  phrasing_ops: 7
  slug: wger-meal-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The mealitem API from Wger — 3 operation(s) for mealitem.
  name: Wger Mealitem API
  phrasing_intents:
  - id: mealitem_list
    intent: List ingredients in a meal
    question: Which ingredients are in a particular meal?
  - id: mealitem_create
    intent: Add an ingredient to a meal
    question: How do I add an ingredient to a meal?
  - id: mealitem_retrieve
    intent: Get a meal ingredient
    question: What ingredient and amount is in a specific meal item?
  - id: mealitem_update
    intent: Replace a meal ingredient
    question: How do I replace an ingredient in a meal?
  - id: mealitem_partial_update
    intent: Change part of a meal ingredient
    question: Can I change just the amount of an ingredient in a meal?
  - id: mealitem_destroy
    intent: Remove an ingredient from a meal
    question: How do I remove an ingredient from a meal?
  - id: mealitem_nutritional_values_retrieve
    intent: Get a meal ingredient's nutrition
    question: What are the calories and macros of an ingredient in a meal?
  phrasing_ops: 7
  slug: wger-mealitem-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The measurement API from Wger — 2 operation(s) for measurement.
  name: Wger Measurement API
  phrasing_intents:
  - id: measurement_list
    intent: List body measurements
    question: How do I see my body measurements for a given date?
  - id: measurement_create
    intent: Record a body measurement
    question: How do I log a new body measurement?
  - id: measurement_retrieve
    intent: Get a body measurement
    question: How do I view one body measurement by id?
  - id: measurement_update
    intent: Replace a body measurement
    question: How do I overwrite an existing measurement with new values?
  - id: measurement_partial_update
    intent: Edit part of a body measurement
    question: How do I change just the notes on an existing measurement?
  - id: measurement_destroy
    intent: Delete a body measurement
    question: How do I remove a body measurement?
  phrasing_ops: 6
  slug: wger-measurement-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The measurement-category API from Wger — 2 operation(s) for measurement-category.
  name: Wger Measurement Category API
  phrasing_intents:
  - id: measurement_category_list
    intent: List measurement categories
    question: What measurement categories are defined for body measurements?
  - id: measurement_category_create
    intent: Create a measurement category
    question: How do I add a new body measurement category?
  - id: measurement_category_retrieve
    intent: Get a measurement category
    question: What unit does a specific measurement category use?
  - id: measurement_category_update
    intent: Replace a measurement category
    question: How do I change both the name and unit of a measurement category?
  - id: measurement_category_partial_update
    intent: Rename or change a measurement category's unit
    question: Can I change just the name of a measurement category?
  - id: measurement_category_destroy
    intent: Delete a measurement category
    question: How do I remove a measurement category?
  phrasing_ops: 6
  slug: wger-measurement-category-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The min-app-version API from Wger — 1 operation(s) for min-app-version.
  name: Wger Min App Version API
  phrasing_intents:
  - id: min_app_version_retrieve
    intent: Get the minimum required app version
    question: What is the minimum version of the mobile app needed to connect to my wger server?
  phrasing_ops: 1
  slug: wger-min-app-version-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The min-server-version API from Wger — 1 operation(s) for min-server-version.
  name: Wger Min Server Version API
  phrasing_intents:
  - id: min_server_version_retrieve
    intent: Get the minimum required server version
    question: What is the minimum server version needed for sync requests?
  phrasing_ops: 1
  slug: wger-min-server-version-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The muscle API from Wger — 2 operation(s) for muscle.
  name: Wger Muscle API
  phrasing_intents:
  - id: muscle_list
    intent: List muscles
    question: Which muscles are on the front of the body?
  - id: muscle_retrieve
    intent: Get a muscle
    question: What is the name of a specific muscle?
  phrasing_ops: 2
  slug: wger-muscle-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The nutritiondiary API from Wger — 3 operation(s) for nutritiondiary.
  name: Wger Nutritiondiary API
  phrasing_intents:
  - id: nutritiondiary_list
    intent: List food log entries
    question: What did I eat each day this week?
  - id: nutritiondiary_create
    intent: Log a food entry
    question: How do I log a meal I ate into my food diary?
  - id: nutritiondiary_retrieve
    intent: Get a food log entry
    question: What did I log in a specific food diary entry?
  - id: nutritiondiary_update
    intent: Replace a food log entry
    question: How do I overwrite a food diary entry completely?
  - id: nutritiondiary_partial_update
    intent: Edit part of a food log entry
    question: Can I change just the amount of a food diary entry?
  - id: nutritiondiary_destroy
    intent: Delete a food log entry
    question: How do I remove a food diary entry?
  - id: nutritiondiary_nutritional_values_retrieve
    intent: Get a food log entry's nutritional values
    question: What are the nutritional values of a food diary entry?
  phrasing_ops: 7
  slug: wger-nutritiondiary-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Nutrition plans, referencing meals and items by ID.
  name: Wger Nutritionplan API
  phrasing_intents:
  - id: nutritionplan_list
    intent: List nutrition plans
    question: Which nutrition plans have I set up?
  - id: nutritionplan_create
    intent: Create a nutrition plan
    question: How do I create a nutrition plan with a calorie goal?
  - id: nutritionplan_retrieve
    intent: Get a nutrition plan
    question: What are the details of one nutrition plan?
  - id: nutritionplan_update
    intent: Replace a nutrition plan
    question: How do I overwrite a nutrition plan's goal values?
  - id: nutritionplan_partial_update
    intent: Change some fields of a nutrition plan
    question: Can I change only the description of a nutrition plan?
  - id: nutritionplan_destroy
    intent: Delete a nutrition plan
    question: How do I delete a nutrition plan?
  - id: nutritionplan_nutritional_values_retrieve
    intent: Get a nutrition plan's totals
    question: What are the total energy, protein and fat of a nutrition plan?
  phrasing_ops: 7
  slug: wger-nutritionplan-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The same plans read-only, with meals, items and their nutritional values expanded inline. Meant for external tools and integrations that want a whole plan in one request, with no IDs left to resolve.
  name: Wger Nutritionplaninfo API
  phrasing_intents:
  - id: nutritionplaninfo_list
    intent: List nutrition plans
    question: Which nutrition plans have I saved?
  - id: nutritionplaninfo_retrieve
    intent: Get a nutrition plan
    question: What are the details of one of my nutrition plans?
  - id: nutritionplaninfo_nutritional_values_retrieve
    intent: Get a nutrition plan's totals
    question: What are the total calories and macros of a nutrition plan?
  phrasing_ops: 3
  slug: wger-nutritionplaninfo-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The powersync-keys API from Wger — 1 operation(s) for powersync-keys.
  name: Wger Powersync Keys API
  phrasing_intents:
  - id: powersync_keys_retrieve
    intent: Get the PowerSync keys for the API
    question: What PowerSync keys does the API use for syncing?
  phrasing_ops: 1
  slug: wger-powersync-keys-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The powersync-token API from Wger — 1 operation(s) for powersync-token.
  name: Wger Powersync Token API
  phrasing_intents:
  - id: powersync_token_retrieve
    intent: Get a PowerSync token
    question: How do I get a PowerSync token for my fitness app?
  phrasing_ops: 1
  slug: wger-powersync-token-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Read-only view of the routine templates published by other users.
  name: Wger Public Templates API
  phrasing_intents:
  - id: public_templates_list
    intent: List public workout templates
    question: Which public workout routines are shared by other users?
  - id: public_templates_retrieve
    intent: Get a public workout template
    question: What exercises and sets does a particular public routine contain?
  phrasing_ops: 2
  slug: wger-public-templates-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Repetitions for a set, per iteration.
  name: Wger Repetitions Config API
  phrasing_intents:
  - id: repetitions_config_list
    intent: List repetition settings
    question: What repetition settings are configured for my exercises?
  - id: repetitions_config_create
    intent: Create a repetition setting
    question: How do I set up a new repetition setting for an exercise?
  - id: repetitions_config_retrieve
    intent: Get a repetition setting
    question: What value and operation does a specific repetition setting have?
  - id: repetitions_config_update
    intent: Replace a repetition setting
    question: How do I overwrite an existing repetition setting completely?
  - id: repetitions_config_partial_update
    intent: Change part of a repetition setting
    question: Can I change just the value of a repetition setting without resending the rest?
  - id: repetitions_config_destroy
    intent: Delete a repetition setting
    question: How do I remove a repetition setting?
  phrasing_ops: 6
  slug: wger-repetitions-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Rest between sets, per iteration.
  name: Wger Rest Config API
  phrasing_intents:
  - id: rest_config_list
    intent: List set configuration objects
    question: What set configuration objects are stored in wger?
  - id: rest_config_create
    intent: Create a set configuration object
    question: How do I add a new set configuration object?
  - id: rest_config_retrieve
    intent: Get a set configuration object
    question: What slot entry and value does a particular rest config object have?
  - id: rest_config_update
    intent: Replace a set configuration object
    question: How do I overwrite a rest config object's slot entry, iteration and value?
  - id: rest_config_partial_update
    intent: Change some fields of a set config object
    question: Can I change just the value of a rest config object?
  - id: rest_config_destroy
    intent: Delete a set configuration object
    question: How do I delete a rest config object?
  phrasing_ops: 6
  slug: wger-rest-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Reps in reserve for a set, per iteration.
  name: Wger Rir Config API
  phrasing_intents:
  - id: rir_config_list
    intent: List RIR configuration entries
    question: What RIR configuration entries exist for my workout routine?
  - id: rir_config_create
    intent: Create an RIR configuration entry
    question: How do I add a new entry to the RIR configuration?
  - id: rir_config_retrieve
    intent: Get an RIR configuration entry
    question: What value and operation does a particular RIR config have?
  - id: rir_config_update
    intent: Replace an RIR configuration entry
    question: How do I overwrite an existing RIR config with new values?
  - id: rir_config_partial_update
    intent: Change fields on an RIR config
    question: Can I change just the value of an RIR config without resending everything?
  - id: rir_config_destroy
    intent: Delete an RIR configuration entry
    question: How do I remove an entry from the RIR configuration?
  phrasing_ops: 6
  slug: wger-rir-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Workout routines. The nested day, slot and config structure is available in one request under `/routine/{id}/structure/`.
  name: Wger Routine API
  phrasing_intents:
  - id: routine_list
    intent: List workout routines
    question: Which workout routines have I created?
  - id: routine_create
    intent: Create a workout routine
    question: How do I create a new workout routine?
  - id: routine_retrieve
    intent: Get a workout routine
    question: What are the details of one routine?
  - id: routine_update
    intent: Replace a workout routine
    question: How do I overwrite a routine's start and end dates?
  - id: routine_partial_update
    intent: Edit a workout routine
    question: Can I change just the name of a routine?
  - id: routine_destroy
    intent: Delete a workout routine
    question: How do I delete a routine?
  - id: routine_date_sequence_display_list
    intent: List a routine's day sequence
    question: What does a routine look like day by day?
  - id: routine_date_sequence_gym_list
    intent: List the day sequence of a workout routine
    question: Can I see the schedule of workouts laid out day by day for a routine?
  phrasing_ops: 11
  slug: wger-routine-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The schema API from Wger — 1 operation(s) for schema.
  name: Wger Schema API
  phrasing_intents:
  - id: schema_retrieve
    intent: Get the API schema
    question: Where can I get the OpenAPI schema for the wger API?
  phrasing_ops: 1
  slug: wger-schema-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Number of sets, per iteration.
  name: Wger Sets Config API
  phrasing_intents:
  - id: sets_config_list
    intent: List workout set configurations
    question: What set configurations are defined for my workout sets?
  - id: sets_config_create
    intent: Create a workout set configuration
    question: How do I define a new set configuration for a workout?
  - id: sets_config_retrieve
    intent: Get a workout set configuration
    question: What value and iteration does a specific set config have?
  - id: sets_config_update
    intent: Replace a workout set configuration
    question: How do I overwrite an existing set config with new values?
  - id: sets_config_partial_update
    intent: Edit fields of a set configuration
    question: Can I change just the value of an existing set config?
  - id: sets_config_destroy
    intent: Delete a workout set configuration
    question: How do I remove a set configuration I no longer use?
  phrasing_ops: 6
  slug: wger-sets-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The setting-repetitionunit API from Wger — 2 operation(s) for setting-repetitionunit.
  name: Wger Setting Repetitionunit API
  phrasing_intents:
  - id: setting_repetitionunit_list
    intent: List repetition units
    question: What units are available for setting repetitions?
  - id: setting_repetitionunit_retrieve
    intent: Get a repetition unit
    question: What does a specific repetition unit measure?
  phrasing_ops: 2
  slug: wger-setting-repetitionunit-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The setting-weightunit API from Wger — 2 operation(s) for setting-weightunit.
  name: Wger Setting Weightunit API
  phrasing_intents:
  - id: setting_weightunit_list
    intent: List weight units
    question: What weight units are available for weights in Wger?
  - id: setting_weightunit_retrieve
    intent: Get a weight unit
    question: How do I look up one weight unit by id?
  phrasing_ops: 2
  slug: wger-setting-weightunit-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The slot API from Wger — 2 operation(s) for slot.
  name: Wger Slot API
  phrasing_intents:
  - id: slot_list
    intent: List routine slots
    question: Which workout slots are set up for a given day?
  - id: slot_create
    intent: Create a routine slot
    question: How do I add a new workout slot to a routine?
  - id: slot_retrieve
    intent: Get a routine slot
    question: What day and order does a specific routine slot have?
  - id: slot_update
    intent: Replace a routine slot
    question: How do I overwrite a workout slot's day and order?
  - id: slot_partial_update
    intent: Edit a routine slot
    question: Can I change just the comment on a routine slot?
  - id: slot_destroy
    intent: Delete a routine slot
    question: How do I remove a workout slot from a routine?
  phrasing_ops: 6
  slug: wger-slot-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The slot-entry API from Wger — 2 operation(s) for slot-entry.
  name: Wger Slot Entry API
  phrasing_intents:
  - id: slot_entry_list
    intent: List exercises in a workout slot
    question: Which exercises are in a particular workout slot?
  - id: slot_entry_create
    intent: Add an exercise to a workout slot
    question: How do I add an exercise to a workout slot?
  - id: slot_entry_retrieve
    intent: Get one workout slot entry
    question: What exercise and type is a specific slot entry?
  - id: slot_entry_update
    intent: Replace a workout slot entry
    question: How do I overwrite a slot entry with a new exercise?
  - id: slot_entry_partial_update
    intent: Edit fields of a workout slot entry
    question: Can I change just the comment on a slot entry?
  - id: slot_entry_destroy
    intent: Delete a workout slot entry
    question: How do I remove an exercise from a workout slot?
  phrasing_ops: 6
  slug: wger-slot-entry-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Read-only view of the routines the user marked as a template, plus their trainer's, if they have one.
  name: Wger Templates API
  phrasing_intents:
  - id: templates_list
    intent: List workout routine templates
    question: Which workout routines are saved as templates?
  - id: templates_retrieve
    intent: Get a workout routine template
    question: What exercises and sets does a saved routine template contain?
  phrasing_ops: 2
  slug: wger-templates-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The token API from Wger — 2 operation(s) for token.
  name: Wger Token API
  phrasing_intents:
  - id: token_refresh_create
    intent: Exchange a refresh token for an access token
    question: How do I get a new access token when my old one expired?
  - id: token_verify_create
    intent: Check whether a JWT is valid
    question: Is this JWT still valid, without getting a new access token?
  phrasing_ops: 2
  slug: wger-token-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The trophy API from Wger — 3 operation(s) for trophy.
  name: Wger Trophy API
  phrasing_intents:
  - id: trophy_list
    intent: List active trophies
    question: What trophies are active in my workout tracker?
  - id: trophy_retrieve
    intent: Get a trophy by ID
    question: How do I look up one trophy by its ID?
  - id: trophy_progress_list
    intent: Get my trophy progress
    question: How far am I from earning each of my trophies?
  phrasing_ops: 3
  slug: wger-trophy-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The upload-powersync-data API from Wger — 1 operation(s) for upload-powersync-data.
  name: Wger Upload Powersync Data API
  phrasing_intents:
  - id: upload_powersync_data_update
    intent: Replace the Powersync data upload
    question: How do I overwrite the Powersync data my app uploaded?
  - id: upload_powersync_data_partial_update
    intent: Patch the Powersync data upload
    question: Can I send only some Powersync rows without replacing the upload?
  - id: upload_powersync_data_destroy
    intent: Delete the Powersync data upload
    question: How do I clear the Powersync data my app uploaded?
  phrasing_ops: 3
  slug: wger-upload-powersync-data-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The user-statistics API from Wger — 2 operation(s) for user-statistics.
  name: Wger User Statistics API
  phrasing_intents:
  - id: user_statistics_list
    intent: List my trophy statistics
    question: What trophies have I earned in wger?
  - id: user_statistics_retrieve
    intent: Get one trophy statistic
    question: What does a specific trophy statistic record show?
  phrasing_ops: 2
  slug: wger-user-statistics-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The user-trophy API from Wger — 2 operation(s) for user-trophy.
  name: Wger User Trophy API
  phrasing_intents:
  - id: user_trophy_list
    intent: List my earned trophies
    question: Which trophies have I earned in wger?
  - id: user_trophy_retrieve
    intent: Get one earned trophy
    question: What does a specific trophy I earned say?
  phrasing_ops: 2
  slug: wger-user-trophy-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The version API from Wger — 1 operation(s) for version.
  name: Wger Version API
  phrasing_intents:
  - id: version_retrieve
    intent: Get the wger application version
    question: Which version of the wger workout app is running?
  phrasing_ops: 1
  slug: wger-version-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The video API from Wger — 2 operation(s) for video.
  name: Wger Video API
  phrasing_intents:
  - id: video_list
    intent: List exercise videos
    question: Which videos are available for a given exercise?
  - id: video_create
    intent: Add an exercise video
    question: How do I upload a video for an exercise?
  - id: video_retrieve
    intent: Get an exercise video
    question: What video URL and license does a specific exercise video have?
  - id: video_update
    intent: Replace an exercise video
    question: How do I overwrite an exercise video's URL and license?
  - id: video_partial_update
    intent: Edit an exercise video's license
    question: Can I change just the license on an exercise video?
  - id: video_destroy
    intent: Delete an exercise video
    question: How do I remove a video from an exercise?
  phrasing_ops: 6
  slug: wger-video-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: Weight for a set, per iteration.
  name: Wger Weight Config API
  phrasing_intents:
  - id: weight_config_list
    intent: List weight progression settings
    question: What weight progression settings are configured for my workout?
  - id: weight_config_create
    intent: Add a weight progression setting
    question: How do I add a new weight progression setting to a workout?
  - id: weight_config_retrieve
    intent: Get a weight progression setting
    question: What value and iteration does a particular weight config setting have?
  - id: weight_config_update
    intent: Replace a weight progression setting
    question: How do I overwrite an existing weight progression setting?
  - id: weight_config_partial_update
    intent: Change part of a weight progression setting
    question: Can I change just the value of an existing weight progression setting?
  - id: weight_config_destroy
    intent: Delete a weight progression setting
    question: How do I remove a weight progression setting?
  phrasing_ops: 6
  slug: wger-weight-config-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The weightentry API from Wger — 2 operation(s) for weightentry.
  name: Wger Weightentry API
  phrasing_intents:
  - id: weightentry_list
    intent: List weight entries
    question: How do I see my weight history?
  - id: weightentry_create
    intent: Record a weight entry
    question: How do I log my weight for today?
  - id: weightentry_retrieve
    intent: Get a weight entry
    question: What weight did I log on a specific date?
  - id: weightentry_update
    intent: Replace a weight entry
    question: How do I correct a weight entry I already logged?
  - id: weightentry_partial_update
    intent: Edit a weight entry
    question: Can I change just the weight on an entry?
  - id: weightentry_destroy
    intent: Delete a weight entry
    question: How do I remove a weight entry?
  phrasing_ops: 6
  slug: wger-weightentry-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The workoutlog API from Wger — 2 operation(s) for workoutlog.
  name: Wger Workoutlog API
  phrasing_intents:
  - id: workoutlog_list
    intent: List workout logs
    question: Which exercises did I log on a given date?
  - id: workoutlog_create
    intent: Log a workout set
    question: How do I record a set I just completed in my workout log?
  - id: workoutlog_retrieve
    intent: Get a workout log entry
    question: What reps and weight did I log for a specific workout log?
  - id: workoutlog_update
    intent: Replace a workout log entry
    question: Can I overwrite a workout log entry entirely with new reps and weight?
  - id: workoutlog_partial_update
    intent: Edit a workout log entry
    question: Can I change just the reps or weight on a workout log entry?
  - id: workoutlog_destroy
    intent: Delete a workout log entry
    question: How do I remove a workout log entry I recorded by mistake?
  phrasing_ops: 6
  slug: wger-workoutlog-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The workoutsession API from Wger — 2 operation(s) for workoutsession.
  name: Wger Workoutsession API
  phrasing_intents:
  - id: workoutsession_list
    intent: List workout sessions
    question: Which workout sessions did I log this week?
  - id: workoutsession_create
    intent: Log a workout session
    question: How do I record a workout session in wger?
  - id: workoutsession_retrieve
    intent: Get a workout session
    question: What routine and notes were in one workout session?
  - id: workoutsession_update
    intent: Replace a workout session
    question: How do I overwrite a workout session's routine and notes?
  - id: workoutsession_partial_update
    intent: Edit part of a workout session
    question: Can I change just the notes on a workout session?
  - id: workoutsession_destroy
    intent: Delete a workout session
    question: How do I delete a workout session I logged by mistake?
  phrasing_ops: 6
  slug: wger-workoutsession-api
- baseURL: https://wger.de/api/v2
  baseurl_source: declared
  description: The User Profile API from Wger — 2 operation(s) for user profile.
  name: Wger User Profile API
  phrasing_intents:
  - id: userprofile_retrieve
    intent: Get my user profile
    question: How do I see my own user profile?
  - id: userprofile_update_legacy
    intent: Update my profile with a POST (wger 2.6 and older)
    question: How do I update my profile on a wger server that still accepts only POST?
  - id: userprofile_update
    intent: Replace my user profile
    question: How do I overwrite my profile with a full update?
  - id: userprofile_partial_update
    intent: Change fields of my user profile
    question: How do I change just my workout reminder settings?
  - id: userprofile_verify_email_create
    intent: Send a profile email verification
    question: How do I confirm my email address for my profile?
  phrasing_ops: 5
  slug: wger-user-profile-api
artifact_total: 76
common:
- group: other
  href: https://artifacts.apis.io/wger/capabilities/wger-capability-edges.yml
  title: Wger Business Capability Map
  type: CapabilityMap
  url: capabilities/wger-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://wger.de/blog/
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/wger-project/wger/blob/master/LICENSE
- group: other
  href: https://artifacts.apis.io/wger/overlays/wger-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wger-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://wger.de
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wger.de/en/software/api
- group: docs
  title: ''
  type: Documentation
  url: https://wger.readthedocs.io/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://wger.de/api/v2/schema/ui
- group: start
  title: ''
  type: GettingStarted
  url: https://wger.readthedocs.io/en/latest/api/api.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wger-project
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/wger-project/wger
- group: operate
  title: ''
  type: Support
  url: https://github.com/wger-project/wger/discussions
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/rPWFv6W
- group: start
  title: ''
  type: SignUp
  url: https://wger.de/en/user/registration
- group: start
  title: ''
  type: Login
  url: https://wger.de/en/user/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wger.de/en/software/terms-of-service
- group: operate
  href: https://artifacts.apis.io/wger/changelog/wger-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wger-changelog.yml
- group: design
  href: https://artifacts.apis.io/wger/lifecycle/wger-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wger-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/wger/lifecycle/wger-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wger-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/wger/packages/wger-packages.yml
  title: ''
  type: Packages
  url: packages/wger-packages.yml
- group: build
  href: https://artifacts.apis.io/wger/packages/wger-packages.yml
  title: ''
  type: SDKs
  url: packages/wger-packages.yml
- group: build
  href: https://artifacts.apis.io/wger/cli/wger-cli.yml
  title: ''
  type: CLI
  url: cli/wger-cli.yml
- group: design
  href: https://artifacts.apis.io/wger/components/wger-components.yml
  title: ''
  type: Components
  url: components/wger-components.yml
- group: agent
  href: https://artifacts.apis.io/wger/mcp/wger-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wger-mcp.yml
- group: build
  href: https://artifacts.apis.io/wger/mcp/wger-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wger-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wger/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wger/llms/wger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wger-llms.txt
- group: agent
  href: https://artifacts.apis.io/wger/well-known/wger-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wger-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wger/security/wger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wger-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wger/security/wger-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wger-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wger/security/wger-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wger-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/wger/plans/wger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wger/rate-limits/wger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wger-rate-limits.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: wger (wger Workout Manager) is a self-hosted, free and open source (AGPL-3.0) fitness, workout, nutrition and body-weight tracker written in Django. Its REST API is served under /api/v2/ on any wger instance — including the project's own hosted instance at wger.de — and publishes a complete OpenAPI 3.0.3 schema generated from the code at /api/v2/schema, covering 129 paths and 254 operations across routines, days, slots and per-iteration progression configs, workout logs and sessions, the community exercise database (exercises, translations, images, videos, muscles, equipment, categories), the ingredient and nutrition-plan catalog with an incremental ingredient-sync feed, body weight, body measurements, galleries and gamification trophies. System-wide reference data (exercises, ingredients, units) is readable without authentication; user-owned data takes a personal API token, a JWT issued via allauth-headless, an OAuth2/OIDC access token, or the session cookie. The project also
  ships a first-party Python API client, a first-party MCP server exposing 85 tools over the same API, React components, Flutter and Android apps, and Docker/Helm deployment stacks.
finops:
- has_sources: true
  method: derived
  name: Wger Finops
  primary_unit: ''
  service_category: ''
  slug: wger-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wger.png
layout: provider
mcp_servers:
- description: First-party MCP server, maintained in the wger-project GitHub organization, that exposes the wger (>= 2.6) fitness/nutrition REST API as MCP tools — routines, workout logging, sessions, the exercise a
  name: wger MCP server
  slug: wger-mcp-server
modified: '2026-10-06'
name: Wger
nav: Providers
network: true
overview: 'Wger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including Check Language API, Check Permission API, Day API, and 60 more. Tagged areas include Public APIs, Fitness, Nutrition, Health, and Open Source.


  The Wger catalog on APIs.io includes 1 Spectral governance ruleset.


  Wger''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, changelog, and 27 more developer resources.'
plans:
- name: Wger Plans Pricing
  plan_count: 0
  slug: wger-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 6
  name: Wger Rate Limits
  slug: wger-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Wger API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 13
  slug: wger-rules
scopes:
- name: Wger Scopes
  scope_count: 5
  slug: wger-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.22
      facet: regulatory
      mean: 12.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.86
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 71.5
    discoverability: 65.0
    operational_transparency: 64.3
  previous_composite: 47.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 63
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wger/wger-2026-06-20T201416.png
security:
- kind: authentication
  name: Wger Authentication
  slug: wger-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Wger Domain Security
  slug: wger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wger Vulnerability Disclosure
  slug: wger-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: wger-build-a-routine
  slug: wger-build-a-routine
  url: https://artifacts.apis.io/wger/skills/wger-build-a-routine.md
- name: wger-log-a-workout
  slug: wger-log-a-workout
  url: https://artifacts.apis.io/wger/skills/wger-log-a-workout.md
- name: wger-log-food-by-barcode
  slug: wger-log-food-by-barcode
  url: https://artifacts.apis.io/wger/skills/wger-log-food-by-barcode.md
- name: wger-track-body-metrics
  slug: wger-track-body-metrics
  url: https://artifacts.apis.io/wger/skills/wger-track-body-metrics.md
slug: wger
tags:
- Public APIs
- Fitness
- Nutrition
- Health
- Open Source
- Self-Hosted
- Workout Tracking
- Django
- REST
website: https://wger.de
---
