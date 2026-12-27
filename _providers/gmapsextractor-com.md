---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for extracting Google Maps data such as business listings, reviews, photos, and contact information.
  name: G Maps Extractor API
  slug: g-maps-extractor-api
- baseURL: https://cloud.gmapsextractor.com
  baseurl_source: declared
  description: 'G Maps Extractor API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: G Maps Extractor API
  slug: gmapsextractor-com-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/gmapsextractor-com/capabilities/gmapsextractor-com-capability-edges.yml
  title: G Maps Extractor Business Capability Map
  type: CapabilityMap
  url: capabilities/gmapsextractor-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gmapsextractor-com/plans/gmapsextractor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gmapsextractor-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gmapsextractor-com/rules/gmapsextractor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gmapsextractor-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gmapsextractor-com/vocabulary/gmapsextractor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gmapsextractor-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/gmapsextractor-com/changelog/gmapsextractor-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gmapsextractor-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/gmapsextractor-com/conformance/gmapsextractor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gmapsextractor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gmapsextractor-com/llms/gmapsextractor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gmapsextractor-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gmapsextractor-com/hosts/gmapsextractor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gmapsextractor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gmapsextractor-com/vendors/gmapsextractor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gmapsextractor-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/gmapsextractor-com/packages/gmapsextractor-com-packages.yml
  title: ''
  type: SDKs
  url: packages/gmapsextractor-com-packages.yml
- group: build
  href: https://artifacts.apis.io/gmapsextractor-com/packages/gmapsextractor-com-packages.yml
  title: ''
  type: Packages
  url: packages/gmapsextractor-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gmapsextractor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gmapsextractor.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gmapsextractor.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://gmapsextractor.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://gmapsextractor.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GMapsExtractor
- group: auth
  href: https://artifacts.apis.io/gmapsextractor-com/security/gmapsextractor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gmapsextractor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gmapsextractor.com/
- group: other
  title: ''
  type: Image
  url: https://webooster.s3.amazonaws.com/imgs/gmapsextractor/share/g-maps-extractor-google-maps-scraper.png
coverage:
  checked: '2026-11-10'
  detail: API reference pages are HTML rendered with JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://gmapsextractor.com/google-maps-scraper-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: G Maps Extractor provides a free Google Maps scraper that allows users to extract emails, phone numbers, websites, reviews, and other business data from Google Maps listings. Users can export the collected information to CSV files quickly, with no credit card required. The service offers both a Chrome/Edge extension and an online API for automated data extraction, catering to marketers, researchers, and businesses seeking to gather location-based leads efficiently.
image: https://webooster.s3.amazonaws.com/imgs/gmapsextractor/share/g-maps-extractor-google-maps-scraper.png
layout: provider
modified: '2026-11-10'
name: G Maps Extractor
nav: Providers
network: true
overview: 'G Maps Extractor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data Extraction, Google Maps, Web Scraping, CSV Export, and Marketing.


  The G Maps Extractor catalog on APIs.io includes 1 Spectral governance ruleset.


  G Maps Extractor''s developer surface includes changelog, pricing, documentation, and 17 more developer resources.'
plans:
- name: G Maps Extractor Plans Pricing
  plan_count: 13
  slug: gmapsextractor-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: G Maps Extractor API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: gmapsextractor-com-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 28.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gmapsextractor-com/gmapsextractor-com-2026-12-08T212606.png
security:
- kind: domain-security
  name: G Maps Extractor Domain Security
  slug: gmapsextractor-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gmapsextractor-com
tags:
- Data Extraction
- Google Maps
- Web Scraping
- CSV Export
- Marketing
website: https://gmapsextractor.com/
---
