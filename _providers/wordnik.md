---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Wordnik Agentic Access
  operation_count: 28
  slug: wordnik-agentic-access
  summary_line: 28 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.wordnik.com/v4
  baseurl_source: declared
  description: API-key status and user authentication operations.
  name: Wordnik Account API
  phrasing_intents:
  - id: getApiTokenStatus
    intent: Check my API key's call quota
    question: How many Wordnik API calls do I have left on my key?
  - id: authenticate
    intent: Authenticate a user with a password
    question: How do I log in to Wordnik as a user with a password?
  - id: authenticatePost
    intent: Authenticate a user with a password in the body
    question: Can I send the password in the request body instead of the query string?
  - id: getLoggedInUser
    intent: Get the user profile for an auth token
    question: Which Wordnik user profile belongs to my auth token?
  - id: getWordListsForLoggedInUser
    intent: List my word lists
    question: What word lists do I own on Wordnik?
  phrasing_ops: 5
  slug: wordnik-account-api
- baseURL: https://api.wordnik.com/v4
  baseurl_source: declared
  description: Operations on a single English word (definitions, etymologies, examples, pronunciations, related words, frequency, hyphenation, phrases, scrabble score, audio).
  name: Wordnik Word API
  phrasing_intents:
  - id: getAudio
    intent: Get audio pronunciations for a word
    question: Can I get an mp3 pronunciation of a word from the American Heritage Dictionary?
  - id: getDefinitions
    intent: Get definitions of a word
    question: What does a word mean according to the dictionaries?
  - id: getEtymologies
    intent: Get a word's etymology
    question: Where does a word come from historically?
  - id: getExamples
    intent: Get example sentences for a word
    question: Can I see how a word is used in real sentences?
  - id: getWordFrequency
    intent: Get a word's usage frequency over time
    question: How common has a word been each year?
  - id: getHyphenation
    intent: Get syllable breaks for a word
    question: How do I split a word into syllables?
  - id: getPhrases
    intent: Get common phrases a word appears in
    question: What phrases commonly include a word?
  - id: getTextPronunciations
    intent: Get text pronunciations of a word
    question: Can I see how a word is spelled out phonetically?
  phrasing_ops: 11
  slug: wordnik-word-api
- baseURL: https://api.wordnik.com/v4
  baseurl_source: declared
  description: Read and write operations on an individual user word list.
  name: Wordnik Word List API
  phrasing_intents:
  - id: getWordListByPermalink
    intent: Get a word list by permalink
    question: How do I fetch a word list using its permalink?
  - id: updateWordList
    intent: Update a word list
    question: Can I rename a word list or change its description?
  - id: deleteWordList
    intent: Delete a word list
    question: How do I delete a word list I no longer need?
  - id: getWordListWords
    intent: List the words in a word list
    question: What words are in a given word list?
  - id: addWordsToWordList
    intent: Add words to a word list
    question: How do I add new words to an existing word list?
  - id: deleteWordsFromWordList
    intent: Remove words from a word list
    question: How do I remove words from a word list?
  phrasing_ops: 6
  slug: wordnik-word-list-api
- baseURL: https://api.wordnik.com/v4
  baseurl_source: declared
  description: Create new user word lists.
  name: Wordnik Word Lists API
  phrasing_intents:
  - id: createWordList
    intent: Create a word list
    question: How do I create a new word list for my Wordnik account?
  phrasing_ops: 1
  slug: wordnik-word-lists-api
- baseURL: https://api.wordnik.com/v4
  baseurl_source: declared
  description: Cross-word operations (random words, reverse-dictionary search, full-text search, word-of-the-day).
  name: Wordnik Words API
  phrasing_intents:
  - id: getRandomWord
    intent: Get a single random word
    question: Can I get one random word from Wordnik?
  - id: getRandomWords
    intent: Get several random words
    question: Can I pull a batch of random words at once?
  - id: reverseDictionary
    intent: Find words matching a description
    question: What word means 'a person who is very good at something'?
  - id: searchWords
    intent: Search words by literal or regex
    question: How do I find words that match a regular expression?
  - id: getWordOfTheDay
    intent: Get the word of the day
    question: What word was Word of the Day today?
  phrasing_ops: 5
  slug: wordnik-words-api
artifact_total: 137
collections:
- collection_type: postman
  name: Wordnik Account API
  slug: postman-wordnik-account-api
- collection_type: postman
  name: Wordnik Account Word API
  slug: postman-wordnik-word-api
- collection_type: postman
  name: Wordnik Account Word List API
  slug: postman-wordnik-word-list-api
- collection_type: postman
  name: Wordnik Account Word Lists API
  slug: postman-wordnik-word-lists-api
- collection_type: postman
  name: Wordnik Account Words API
  slug: postman-wordnik-words-api
- collection_type: open
  name: Wordnik Account API
  slug: open-wordnik-account-api
- collection_type: open
  name: Wordnik Account Word API
  slug: open-wordnik-word-api
- collection_type: open
  name: Wordnik Account Word List API
  slug: open-wordnik-word-list-api
- collection_type: open
  name: Wordnik Account Word Lists API
  slug: open-wordnik-word-lists-api
- collection_type: open
  name: Wordnik Account Words API
  slug: open-wordnik-words-api
- collection_type: open
  name: Wordnik
  slug: open-wordnik
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wordnik/overview
- group: agent
  href: https://artifacts.apis.io/wordnik/agentic-access/wordnik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wordnik-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wordnik/security/wordnik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordnik-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wordnik/authentication/wordnik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wordnik-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wordnik.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wordnik.com
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.wordnik.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wordnik.com/gettingstarted
- group: start
  title: ''
  type: Signup
  url: https://www.wordnik.com/signup
- group: company
  title: ''
  type: Blog
  url: https://blog.wordnik.com
- group: operate
  title: ''
  type: StatusPage
  url: https://github.com/wordnik/wordnik-status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wordnik
- group: operate
  title: ''
  type: Support
  url: mailto:apiteam@wordnik.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wordnik.com/about
- group: commercial
  href: https://artifacts.apis.io/wordnik/plans/wordnik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wordnik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wordnik/rate-limits/wordnik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wordnik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wordnik/finops/wordnik-finops.yml
  title: ''
  type: FinOps
  url: finops/wordnik-finops.yml
- group: design
  href: https://artifacts.apis.io/wordnik/vocabulary/wordnik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wordnik-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wordnik/rules/wordnik-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/wordnik-rules.yml
- group: design
  href: https://artifacts.apis.io/wordnik/json-ld/wordnik-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/wordnik-context.jsonld
- group: other
  title: Wordnik Public Word List
  type: OpenSource
  url: https://github.com/wordnik/wordlist
- group: other
  title: NYT First Said
  type: OpenSource
  url: https://github.com/wordnik/nyt-first-said
- group: other
  title: Language Museums Dataset
  type: OpenSource
  url: https://github.com/wordnik/language-museums
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Wordnik is the largest online English dictionary by number of words. Its v4 REST API exposes definitions from five dictionaries, etymologies, real example sentences from millions of sources, audio pronunciations, related-word relationships, frequency over time, hyphenation, bi-gram phrases, scrabble scores, random words, reverse-dictionary lookup, word-of-the-day, and authenticated user word lists.
examples:
- key_count: 6
  name: Wordnik Api Token Status Example
  slug: wordnik-api-token-status-example
- key_count: 14
  name: Wordnik Audio File Example
  slug: wordnik-audio-file-example
- key_count: 2
  name: Wordnik Audio Type Example
  slug: wordnik-audio-type-example
- key_count: 3
  name: Wordnik Authentication Token Example
  slug: wordnik-authentication-token-example
- key_count: 5
  name: Wordnik Bigram Example
  slug: wordnik-bigram-example
- key_count: 2
  name: Wordnik Category Example
  slug: wordnik-category-example
- key_count: 2
  name: Wordnik Citation Example
  slug: wordnik-citation-example
- key_count: 2
  name: Wordnik Content Provider Example
  slug: wordnik-content-provider-example
- key_count: 16
  name: Wordnik Definition Example
  slug: wordnik-definition-example
- key_count: 2
  name: Wordnik Definition Search Results Example
  slug: wordnik-definition-search-results-example
- key_count: 12
  name: Wordnik Example Example
  slug: wordnik-example-example
- key_count: 2
  name: Wordnik Example Search Results Example
  slug: wordnik-example-search-results-example
- key_count: 1
  name: Wordnik Example Usage Example
  slug: wordnik-example-usage-example
- key_count: 2
  name: Wordnik Facet Example
  slug: wordnik-facet-example
- key_count: 2
  name: Wordnik Facet Value Example
  slug: wordnik-facet-value-example
- key_count: 2
  name: Wordnik Frequency Example
  slug: wordnik-frequency-example
- key_count: 5
  name: Wordnik Frequency Summary Example
  slug: wordnik-frequency-summary-example
- key_count: 2
  name: Wordnik Label Example
  slug: wordnik-label-example
- key_count: 4
  name: Wordnik Note Example
  slug: wordnik-note-example
- key_count: 3
  name: Wordnik Part Of Speech Example
  slug: wordnik-part-of-speech-example
- key_count: 7
  name: Wordnik Related Example
  slug: wordnik-related-example
- key_count: 3
  name: Wordnik Root Example
  slug: wordnik-root-example
- key_count: 11
  name: Wordnik Scored Word Example
  slug: wordnik-scored-word-example
- key_count: 1
  name: Wordnik Scrabble Score Result Example
  slug: wordnik-scrabble-score-result-example
- key_count: 6
  name: Wordnik Sentence Example
  slug: wordnik-sentence-example
- key_count: 4
  name: Wordnik Simple Definition Example
  slug: wordnik-simple-definition-example
- key_count: 4
  name: Wordnik Simple Example Example
  slug: wordnik-simple-example-example
- key_count: 1
  name: Wordnik String Value Example
  slug: wordnik-string-value-example
- key_count: 3
  name: Wordnik Syllable Example
  slug: wordnik-syllable-example
- key_count: 3
  name: Wordnik Text Pron Example
  slug: wordnik-text-pron-example
- key_count: 8
  name: Wordnik User Example
  slug: wordnik-user-example
- key_count: 11
  name: Wordnik Word List Example
  slug: wordnik-word-list-example
- key_count: 7
  name: Wordnik Word List Word Example
  slug: wordnik-word-list-word-example
- key_count: 6
  name: Wordnik Word Object Example
  slug: wordnik-word-object-example
- key_count: 12
  name: Wordnik Word Of The Day Example
  slug: wordnik-word-of-the-day-example
- key_count: 3
  name: Wordnik Word Search Result Example
  slug: wordnik-word-search-result-example
- key_count: 2
  name: Wordnik Word Search Results Example
  slug: wordnik-word-search-results-example
finops:
- has_sources: true
  method: derived
  name: Wordnik Finops
  primary_unit: calls/hour
  service_category: ''
  slug: wordnik-finops
  template: false
image: https://wordnik.com/img/logo-wordnik-home.png
json_schemas:
- name: ApiTokenStatus
  property_count: 6
  slug: wordnik-api-token-status
- name: AudioFile
  property_count: 14
  slug: wordnik-audio-file
- name: AudioType
  property_count: 2
  slug: wordnik-audio-type
- name: AuthenticationToken
  property_count: 3
  slug: wordnik-authentication-token
- name: Bigram
  property_count: 5
  slug: wordnik-bigram
- name: Category
  property_count: 2
  slug: wordnik-category
- name: Citation
  property_count: 2
  slug: wordnik-citation
- name: ContentProvider
  property_count: 2
  slug: wordnik-content-provider
- name: Definition
  property_count: 16
  slug: wordnik-definition
- name: DefinitionSearchResults
  property_count: 2
  slug: wordnik-definition-search-results
- name: Example
  property_count: 12
  slug: wordnik-example
- name: ExampleSearchResults
  property_count: 2
  slug: wordnik-example-search-results
- name: ExampleUsage
  property_count: 1
  slug: wordnik-example-usage
- name: Facet
  property_count: 2
  slug: wordnik-facet
- name: FacetValue
  property_count: 2
  slug: wordnik-facet-value
- name: Frequency
  property_count: 2
  slug: wordnik-frequency
- name: FrequencySummary
  property_count: 5
  slug: wordnik-frequency-summary
- name: Label
  property_count: 2
  slug: wordnik-label
- name: Note
  property_count: 4
  slug: wordnik-note
- name: PartOfSpeech
  property_count: 3
  slug: wordnik-part-of-speech
- name: Related
  property_count: 7
  slug: wordnik-related
- name: Root
  property_count: 3
  slug: wordnik-root
- name: ScoredWord
  property_count: 11
  slug: wordnik-scored-word
- name: ScrabbleScoreResult
  property_count: 1
  slug: wordnik-scrabble-score-result
- name: Sentence
  property_count: 6
  slug: wordnik-sentence
- name: SimpleDefinition
  property_count: 4
  slug: wordnik-simple-definition
- name: SimpleExample
  property_count: 4
  slug: wordnik-simple-example
- name: StringValue
  property_count: 1
  slug: wordnik-string-value
- name: Syllable
  property_count: 3
  slug: wordnik-syllable
- name: TextPron
  property_count: 3
  slug: wordnik-text-pron
- name: User
  property_count: 8
  slug: wordnik-user
- name: WordList
  property_count: 11
  slug: wordnik-word-list
- name: WordListWord
  property_count: 7
  slug: wordnik-word-list-word
- name: WordObject
  property_count: 6
  slug: wordnik-word-object
- name: WordOfTheDay
  property_count: 12
  slug: wordnik-word-of-the-day
- name: WordSearchResult
  property_count: 3
  slug: wordnik-word-search-result
- name: WordSearchResults
  property_count: 2
  slug: wordnik-word-search-results
json_structures:
- name: Wordnik Api Token Status Structure
  property_count: 6
  slug: wordnik-api-token-status-structure
- name: Wordnik Audio File Structure
  property_count: 14
  slug: wordnik-audio-file-structure
- name: Wordnik Audio Type Structure
  property_count: 2
  slug: wordnik-audio-type-structure
- name: Wordnik Authentication Token Structure
  property_count: 3
  slug: wordnik-authentication-token-structure
- name: Wordnik Bigram Structure
  property_count: 5
  slug: wordnik-bigram-structure
- name: Wordnik Category Structure
  property_count: 2
  slug: wordnik-category-structure
- name: Wordnik Citation Structure
  property_count: 2
  slug: wordnik-citation-structure
- name: Wordnik Content Provider Structure
  property_count: 2
  slug: wordnik-content-provider-structure
- name: Wordnik Definition Search Results Structure
  property_count: 2
  slug: wordnik-definition-search-results-structure
- name: Wordnik Definition Structure
  property_count: 16
  slug: wordnik-definition-structure
- name: Wordnik Example Search Results Structure
  property_count: 2
  slug: wordnik-example-search-results-structure
- name: Wordnik Example Structure
  property_count: 12
  slug: wordnik-example-structure
- name: Wordnik Example Usage Structure
  property_count: 1
  slug: wordnik-example-usage-structure
- name: Wordnik Facet Structure
  property_count: 2
  slug: wordnik-facet-structure
- name: Wordnik Facet Value Structure
  property_count: 2
  slug: wordnik-facet-value-structure
- name: Wordnik Frequency Structure
  property_count: 2
  slug: wordnik-frequency-structure
- name: Wordnik Frequency Summary Structure
  property_count: 5
  slug: wordnik-frequency-summary-structure
- name: Wordnik Label Structure
  property_count: 2
  slug: wordnik-label-structure
- name: Wordnik Note Structure
  property_count: 4
  slug: wordnik-note-structure
- name: Wordnik Part Of Speech Structure
  property_count: 3
  slug: wordnik-part-of-speech-structure
- name: Wordnik Related Structure
  property_count: 7
  slug: wordnik-related-structure
- name: Wordnik Root Structure
  property_count: 3
  slug: wordnik-root-structure
- name: Wordnik Scored Word Structure
  property_count: 11
  slug: wordnik-scored-word-structure
- name: Wordnik Scrabble Score Result Structure
  property_count: 1
  slug: wordnik-scrabble-score-result-structure
- name: Wordnik Sentence Structure
  property_count: 6
  slug: wordnik-sentence-structure
- name: Wordnik Simple Definition Structure
  property_count: 4
  slug: wordnik-simple-definition-structure
- name: Wordnik Simple Example Structure
  property_count: 4
  slug: wordnik-simple-example-structure
- name: Wordnik String Value Structure
  property_count: 1
  slug: wordnik-string-value-structure
- name: Wordnik Syllable Structure
  property_count: 3
  slug: wordnik-syllable-structure
- name: Wordnik Text Pron Structure
  property_count: 3
  slug: wordnik-text-pron-structure
- name: Wordnik User Structure
  property_count: 8
  slug: wordnik-user-structure
- name: Wordnik Word List Structure
  property_count: 11
  slug: wordnik-word-list-structure
- name: Wordnik Word List Word Structure
  property_count: 7
  slug: wordnik-word-list-word-structure
- name: Wordnik Word Object Structure
  property_count: 6
  slug: wordnik-word-object-structure
- name: Wordnik Word Of The Day Structure
  property_count: 12
  slug: wordnik-word-of-the-day-structure
- name: Wordnik Word Search Result Structure
  property_count: 3
  slug: wordnik-word-search-result-structure
- name: Wordnik Word Search Results Structure
  property_count: 2
  slug: wordnik-word-search-results-structure
jsonld:
- class_count: 37
  name: Wordnik Context
  property_count: 116
  slug: wordnik-context
layout: provider
modified: '2026-05-29'
name: Wordnik
nav: Providers
network: true
overview: 'Wordnik publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Word API, Word List API, and 2 more. Tagged areas include Dictionaries, Word Data, English, Lexicography, and Public APIs.


  The Wordnik catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Wordnik''s developer surface includes authentication, documentation, pricing, getting-started guide, signup flow, engineering blog, support, and 17 more developer resources.'
plans:
- name: Wordnik Plans Pricing
  plan_count: 4
  slug: wordnik-plans-pricing
- name: Wordnik Price Estimates
  plan_count: 0
  slug: wordnik-price-estimates
random_paper: 6
rate_limits:
- limit_count: 5
  name: Wordnik Rate Limits
  slug: wordnik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wordnik — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wordnik-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends: []
  name: Wordnik API Rules
  rule_count: 45
  severity_counts:
    error: 9
    hint: 0
    info: 6
    warn: 30
  slug: wordnik-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.63
  coverage:
    artifact_dirs: 27
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 27.3
    contract_quality: 59.8
    developer_ergonomics: 57.0
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wordnik/wordnik-2026-06-20T201543.png
security:
- kind: authentication
  name: Wordnik Authentication
  slug: wordnik-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Wordnik Domain Security
  slug: wordnik-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: wordnik
tags:
- Dictionaries
- Word Data
- English
- Lexicography
- Public APIs
website: https://wordnik.com
---
