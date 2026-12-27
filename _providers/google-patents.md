---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Google Patents publishes no REST API of its own. Its programmatic route is the Google Patents Public Datasets on BigQuery (patents-public-data), queried with SQL through the Google Cloud BigQuery API;
  name: Google Patents Public Datasets
  slug: google-patents-public-datasets
- baseURL: https://risc.googleapis.com
  baseurl_source: declared
  description: The Repos API from Google Patents, for repos.
  name: Google Patents Repos API
  slug: google-patents-repos-api
- baseURL: https://risc.googleapis.com
  baseurl_source: declared
  description: The V1Beta API from Google Patents, for v1beta.
  name: Google Patents V1Beta API
  slug: google-patents-v1beta-api
artifact_total: 8
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.googleblog.com/getting-started-is-the-hardest-part-find-inspiration-with-apps-script-samples/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.googleblog.com/
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: other
  href: https://artifacts.apis.io/google-patents/vendors/google-patents-vendors.yml
  title: ''
  type: Vendors
  url: vendors/google-patents-vendors.yml
- group: auth
  href: https://artifacts.apis.io/google-patents/well-known/google-patents-google-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-patents-google-security.txt
- group: agent
  href: https://artifacts.apis.io/google-patents/well-known/google-patents-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-patents-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-patents/hosts/google-patents-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-patents-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: auth
  href: https://artifacts.apis.io/google-patents/security/google-patents-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-patents-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-patents/security/google-patents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-patents-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patents.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-patents/terms/google-patents-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-patents-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-patents/eligibility/google-patents-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-patents-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-patents/ai-preferences/google-patents-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-patents-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-patents/data-license/google-patents-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-patents-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/google/patents-public-data
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/google/patents-public-data
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/topics/public-datasets/google-patents-public-datasets-connecting-public-paid-and-private-patent-data
coverage:
  checked: '2026-11-12'
  detail: patents.google.com serves a search UI only (no openapi.json, llms.txt or agent card; developers.google.com/patents is a 404); bulk access is the BigQuery patents-public-data dataset, not a Google Patents API.
  evidence:
  - status: 404
    url: https://developers.google.com/patents
  - status: 404
    url: https://patents.google.com/openapi.json
  - status: 200
    url: https://github.com/google/patents-public-data
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Google Patents is a free public search engine provided by Google that allows users to search the full text of patents and patent applications from around the world. It aggregates data from multiple patent offices, offering advanced search filters, citation analysis, and the ability to view legal status and family information. The service is accessible via a web interface and supports programmatic access through Google’s broader APIs ecosystem, enabling developers to integrate patent data into their applications for research, analytics, and intellectual property management.
json_schemas:
- name: PostV1BetaModelsGemini35FlashGeneratecontentRequest
  property_count: 1
  slug: google-patents-post-v1-beta-models-gemini35-flash-generatecontent-request
jsonld:
- class_count: 1
  name: Google Patents Context
  property_count: 1
  slug: google-patents-context
layout: provider
modified: '2026-11-12'
name: Google Patents
nav: Providers
network: true
overview: 'Google Patents is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Repos API, V1Beta API, and 1 more. Tagged areas include Company, Patents, Search, Intellectual Property, and Google.


  The Google Patents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Patents'' developer surface includes getting-started guide, documentation, engineering blog, and 16 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Google Patents API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: google-patents-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 17.9
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 29.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-patents/google-patents-2026-11-03T132937.png
security:
- kind: domain-security
  name: Google Patents Domain Security
  slug: google-patents-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Patents Vulnerability Disclosure
  slug: google-patents-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-patents
tags:
- Company
- Patents
- Search
- Intellectual Property
- Google
website: https://patents.google.com/
---
