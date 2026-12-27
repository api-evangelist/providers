---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Datamuse Agentic Access
  operation_count: 4
  slug: datamuse-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.datamuse.com
  baseurl_source: declared
  conformant_ops: 1
  description: Word-finding queries combining semantic, phonetic, orthographic, and vocabulary constraints.
  name: Datamuse Words API
  slug: datamuse-words-api
- baseURL: https://api.datamuse.com
  baseurl_source: declared
  description: The Pets API from Datamuse — 1 operation(s) for pets.
  name: Datamuse Pets API
  slug: datamuse-pets-api
artifact_total: 53
collections:
- collection_type: open
  name: Datamuse Suggestions API
  slug: open-datamuse-suggestions-api
- collection_type: open
  name: Datamuse Suggestions Words API
  slug: open-datamuse-words-api
- collection_type: open
  name: Datamuse API
  slug: open-datamuse
common:
- group: design
  href: https://artifacts.apis.io/datamuse/rules/datamuse-rules.yml
  title: ''
  type: Spectral
  url: rules/datamuse-rules.yml
- group: design
  href: https://artifacts.apis.io/datamuse/rules/datamuse-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/datamuse-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/datamuse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datamuse/data-model/datamuse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datamuse-data-model.yml
- group: design
  href: https://artifacts.apis.io/datamuse/errors/datamuse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datamuse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datamuse/conformance/datamuse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datamuse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datamuse/well-known/datamuse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datamuse-well-known.yml
- group: other
  href: https://artifacts.apis.io/datamuse/hosts/datamuse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datamuse-hosts.yml
- group: build
  href: https://artifacts.apis.io/datamuse/integrations/datamuse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datamuse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/datamuse/vendors/datamuse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datamuse-vendors.yml
- group: build
  href: https://artifacts.apis.io/datamuse/packages/datamuse-packages.yml
  title: ''
  type: Packages
  url: packages/datamuse-packages.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/datamuse/overview
- group: company
  title: ''
  type: Blog
  url: https://www.datamuse.com/blog/
- group: agent
  href: https://artifacts.apis.io/datamuse/agentic-access/datamuse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datamuse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/datamuse/security/datamuse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datamuse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datamuse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.datamuse.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.datamuse.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datamuse.com/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datamuse.com/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datamuse.com/api/
- group: operate
  title: ''
  type: Support
  url: https://www.datamuse.com/api/
- group: design
  href: https://artifacts.apis.io/datamuse/rules/datamuse-rules.yml
  title: ''
  type: SpectralRules
  url: rules/datamuse-rules.yml
- group: design
  href: https://artifacts.apis.io/datamuse/vocabulary/datamuse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datamuse-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/datamuse/plans/datamuse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datamuse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datamuse/rate-limits/datamuse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datamuse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datamuse/finops/datamuse-finops.yml
  title: ''
  type: FinOps
  url: finops/datamuse-finops.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: ''
  type: SDKs
  url: https://github.com/sjblair/Datamuse4J
- group: build
  title: ''
  type: SDKs
  url: https://github.com/gmarmstrong/python-datamuse
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ansteh/datamuse
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ezefranca/datamuse-swift
- group: build
  title: ''
  type: SDKs
  url: https://github.com/owenvoke/datamuse-php-api-wrapper
- group: build
  title: ''
  type: SDKs
  url: https://github.com/kostaspt/go-datamuse
- group: build
  title: ''
  type: SDKs
  url: https://github.com/slogemann1/datamuse-api-wrapper
- group: build
  title: ''
  type: SDKs
  url: https://github.com/benhess02/DatamuseDotNet
- group: build
  title: ''
  type: SDKs
  url: https://github.com/mosegontar/rubymuse
- group: build
  title: ''
  type: Tools
  url: https://github.com/lacausecrypto/datamuse-mcp
- group: build
  title: ''
  type: Tools
  url: https://github.com/pipeworx-io/mcp-datamuse
- group: build
  title: ''
  type: Tools
  url: https://github.com/bhayanak/datamuse-mcp-server
- group: build
  title: ''
  type: Tools
  url: https://github.com/pipeworx-io/mcp-words
- group: build
  title: ''
  type: Tools
  url: https://github.com/Eyalm321/multilingual-dictionary-mcp
- group: commercial
  href: https://artifacts.apis.io/datamuse/terms/datamuse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datamuse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datamuse/privacy/datamuse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datamuse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datamuse/eligibility/datamuse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datamuse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/datamuse/data-license/datamuse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datamuse-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Datamuse documentation lacks an OpenAPI/AsyncAPI/GraphQL spec for its own API; the discovered openapi.yaml describes OneLook.
  evidence:
  - status: 200
    url: https://www.datamuse.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Datamuse operates a word-finding query engine and lexical search service for developers, educators, and creative-writing applications. The Datamuse API exposes a /words endpoint that finds words matching a rich combination of semantic, phonetic, orthographic, and vocabulary constraints (means-like, sounds-like, spelled-like, synonyms, antonyms, hypernyms, meronyms, triggers, rhymes, homophones, and more) plus a /sug autocomplete endpoint. Free for non-commercial use up to 100,000 requests per day with no API key required; commercial use, custom vocabularies, and higher rate limits are available via a paid commercial agreement. Datamuse also runs OneLook, OneLook Thesaurus, RhymeZone, Rimar.io, and CivicSearch — consumer-facing word search tools built on the same lexical infrastructure.
examples:
- key_count: 3
  name: Datamuse Getsuggestions Example
  slug: datamuse-getsuggestions-example
- key_count: 3
  name: Datamuse Getwords Example
  slug: datamuse-getwords-example
features:
- description: Reverse-dictionary semantic constraint finding words whose meaning matches an input string of any length.
  name: Means Like (ml)
- description: Phonetic constraint returning words pronounced similarly to a given input using a text-to-phonemes algorithm.
  name: Sounds Like (sl)
- description: Orthographic constraint with wildcard pattern matching (* for any chars, ? for a single char).
  name: Spelled Like (sp)
- description: Twelve lexical relations including synonyms, antonyms, hypernyms, hyponyms, holonyms, meronyms, triggers, frequent followers/predecessors, rhymes, near-rhymes, homophones, and consonant matches.
  name: Predefined Relations (rel_*)
- description: Topics, left-context (lc), and right-context (rc) parameters skew results toward a document theme or surrounding words.
  name: Context Ranking
- description: Optional metadata flags add definitions, parts of speech, syllable counts, pronunciations, and corpus frequency to each word.
  name: Lexical Metadata (md)
- description: Default Arpabet pronunciations or IPA via the ipa flag, drawing on the CMU Pronouncing Dictionary.
  name: Pronunciation Formats
- description: Default English (550k terms) and Spanish (500k terms) vocabularies; custom domain vocabularies available on request.
  name: Multilingual Vocabularies
- description: Intelligent prefix suggestions with spelling correction and semantic fallback when exact matches are unavailable.
  name: Autocomplete (/sug)
- description: Free non-commercial use up to 100,000 requests per day without an account or API token; HTTPS and HTTP both supported.
  name: No API Key Required
- description: Prepends the result list with a record describing the query string, useful for one-shot word-metadata lookups.
  name: Query Echo (qe)
finops:
- has_sources: true
  method: derived
  name: Datamuse Finops
  primary_unit: ''
  service_category: ''
  slug: datamuse-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datamuse.png
integrations:
- description: Datamuse's flagship word search engine indexing 10M+ words across 1000+ dictionaries; built on the same backend.
  name: OneLook
- description: Reverse-dictionary and thesaurus product available on web, as a Google Docs add-on, and as an iOS/Mac app.
  name: OneLook Thesaurus
- description: Rhyming dictionary and writing tool partnered with Merriam-Webster, available on web and mobile.
  name: RhymeZone
- description: Spanish-language rhyming dictionary and thesaurus powered by Datamuse's Spanish vocabulary.
  name: Rimar.io
- description: Local government meeting search engine covering 700+ jurisdictions across the US and Canada.
  name: CivicSearch
- description: Princeton lexical database supplying synonyms, antonyms, hypernyms, hyponyms, holonyms, and meronyms.
  name: WordNet 3.0
- description: Source for Arpabet pronunciations and the basis for phonetic constraints (sl, rel_rhy, rel_hom, rel_cns).
  name: CMU Pronouncing Dictionary
- description: Corpus underpinning frequency scores and the rel_jja, rel_jjb, rel_bga, rel_bgb statistical relations.
  name: Google Books Ngrams
- description: Source of definitions returned via the md=d metadata flag.
  name: Wiktionary
- description: Corpus and embedding sources contributing to means-like and trigger relations.
  name: word2vec / Paraphrase Database
- description: Community plugin embedding Datamuse-powered thesaurus and reverse-dictionary directly into Obsidian.
  name: Obsidian Wordy Plugin
- description: Multiple community MCP servers (lacausecrypto/datamuse-mcp, pipeworx-io/mcp-datamuse, bhayanak/datamuse-mcp-server) expose the API to LLM agents.
  name: Model Context Protocol Servers
json_schemas:
- name: Datamuse Suggestion
  property_count: 2
  slug: datamuse-suggestion
- name: Datamuse Word
  property_count: 6
  slug: datamuse-word
json_structures:
- name: Datamuse Suggestion Structure
  property_count: 0
  slug: datamuse-suggestion-structure
- name: Datamuse Word Structure
  property_count: 0
  slug: datamuse-word-structure
jsonld:
- class_count: 14
  name: Datamuse Context
  property_count: 6
  slug: datamuse-context
layout: provider
modified: '2026-10-06'
name: Datamuse
nav: Providers
network: true
overview: 'Datamuse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Words API and Pets API. Tagged areas include Word Finding, Lexical Search, Natural-Language, Vocabulary, and Synonyms.


  The Datamuse catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Datamuse''s developer surface includes engineering blog, documentation, API reference, pricing, support, tooling, and 40 more developer resources.'
plans:
- name: Datamuse Plans Pricing
  plan_count: 0
  slug: datamuse-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Datamuse Rate Limits
  slug: datamuse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Datamuse — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: datamuse-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Datamuse API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 6
  slug: datamuse-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.24
  coverage:
    artifact_dirs: 34
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 47.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datamuse/datamuse-2026-08-17T083151.png
security:
- kind: domain-security
  name: Datamuse Domain Security
  slug: datamuse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: datamuse
solutions:
- description: Up to 100,000 requests per day with no API key, no signup, suitable for prototypes, hobby projects, research, and non-commercial education.
  name: Free Non-Commercial Tier
- description: Custom contract for production traffic in customer-facing applications, higher quotas, custom vocabularies, and SLA — pricing on request.
  name: Commercial Plan
- description: Domain-specific term lists (medical, legal, gaming, internal jargon) hosted on Datamuse infrastructure with all standard relations.
  name: Custom Vocabulary Hosting
tags:
- Word Finding
- Lexical Search
- Natural-Language
- Vocabulary
- Synonyms
- Antonyms
- Rhymes
- Phonetics
- Semantic Search
- Reverse Dictionary
- Autocomplete
- Wordplay
- Creative Writing
- Vocabulary Apps
- Word Games
- Linguistics
- Open Source Projects
- Public APIs
use_cases:
- description: Power flashcards, quizzes, and language-learning apps with synonyms, antonyms, and related-word lookups.
  name: Vocabulary Building Apps
- description: Drive rhyme finders, thesaurus add-ins, and reverse-dictionary lookups for poetry, songwriting, and copywriting.
  name: Creative Writing Tools
- description: Generate clues, fill patterns with sp wildcards, and validate word lists for crosswords, hangman, and word ladders.
  name: Word Games and Puzzles
- description: Provide intelligent prefix suggestions with spelling correction in search bars and form fields.
  name: Autocomplete and Type-Ahead
- description: Add definitions, syllable counts, and pronunciations to reading apps, ESL tools, and accessibility software.
  name: Educational Software
- description: Expand a user's search terms with semantically related words to improve recall in document or product search.
  name: Search Query Expansion
- description: Look up word relations, frequencies, and pronunciations as features for downstream NLP pipelines.
  name: NLP Pre-Processing
- description: Combine sounds-like, means-like, and spelled-like constraints to brainstorm brand, domain, or product names.
  name: Brand and Product Naming
website: https://www.datamuse.com/
---
