---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: Performs detailed multilingual sentiment analysis of texts from different sources, returning polarity, agreement, subjectivity, irony, and confidence scores at document, sentence, and segment levels.
  name: Sentiment Analysis API
  slug: sentiment-analysis-api
- description: Identifies and extracts named entities (people, places, organizations) and abstract concepts within text, providing relevance scores and ontology types.
  name: Topics Extraction API
  slug: topics-extraction-api
- description: Assigns one or more classes to a text according to content using predefined or custom taxonomy models, supporting multilingual classification with configurable hierarchy expansion.
  name: Text Classification API
  slug: text-classification-api
- description: Detects the language in which a given text is written, returning ISO-639 codes and confidence scores for multiple candidate languages.
  name: Language Identification API
  slug: language-identification-api
- description: Premium API that performs deep semantic text classification using advanced rule-based and machine learning models, supporting polarity and verbose output modes.
  name: Deep Categorization API
  slug: deep-categorization-api
- description: Groups a set of texts by thematic similarity, returning clusters with titles, relevance scores, and document lists. Supports multiple clustering modes and custom stopword lists.
  name: Text Clustering API
  slug: text-clustering-api
- description: Semantically tags content for corporate reputation analysis, identifying entities and assigning reputational categories with polarity scores to support brand monitoring use cases.
  name: Corporate Reputation API
  slug: corporate-reputation-api
- description: Automatically extracts a summary from a document by selecting the most relevant sentences, with configurable sentence count output.
  name: Summarization API
  slug: summarization-api
- description: Extracts structural sections from markup documents including title, headings, abstract, and email fields such as from, to, cc, and subject.
  name: Document Structure API
  slug: document-structure-api
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://www.meaningcloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.meaningcloud.com/developer/apis
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/MeaningCloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meaningcloud
- group: company
  title: ''
  type: Blog
  url: https://www.meaningcloud.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meaningcloud.com/products/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.meaningcloud.com/developer/support
- group: other
  title: ''
  type: X
  url: https://x.com/meaningcloud
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/meaningcloud/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/meaningcloud/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/meaningcloud/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: MeaningCloud is a cloud-based text analytics and natural language processing REST API platform providing sentiment analysis, topic extraction, text classification, language detection, document clustering, corporate reputation analysis, document structure extraction, and deep semantic analysis across multiple languages.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meaningcloud.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: MeaningCloud
nav: Providers
network: true
overview: 'MeaningCloud is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Text Analytics, Natural Language Processing, Sentiment Analysis, Topic Extraction, and Text Classification.


  The MeaningCloud catalog on APIs.io includes 1 JSON-LD context.


  MeaningCloud''s developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Plans
  plan_count: 5
  slug: plans
random_paper: 30
rate_limits:
- limit_count: 6
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 14.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 5.8
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: meaningcloud
tags:
- Text Analytics
- Natural Language Processing
- Sentiment Analysis
- Topic Extraction
- Text Classification
- Language Detection
- Semantic Analysis
website: https://www.meaningcloud.com
---
