---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: besot Agentic Access
  operation_count: 13
  slug: besot-com-agentic-access
  summary_line: 13 operations
api_count: 5
apis:
- baseURL: https://thebesot.com/catalogue
  baseurl_source: declared
  conformant_ops: 0
  description: The Artists API from besot, for artists.
  name: besot Artists API
  slug: besot-com-artists-api
- baseURL: https://bestaffiliateprograms.cc/v1
  baseurl_source: declared
  description: The Categories API from besot, for categories.
  name: besot Categories API
  slug: besot-com-categories-api
- baseURL: https://thebesot.com/catalogue
  baseurl_source: declared
  conformant_ops: 0
  description: The Collections API from besot, for collections.
  name: besot Collections API
  slug: besot-com-collections-api
- baseURL: https://thebesot.com/catalogue
  baseurl_source: declared
  conformant_ops: 0
  description: The Designers API from besot, for designers.
  name: besot Designers API
  slug: besot-com-designers-api
- baseURL: https://thebesot.com/catalogue
  baseurl_source: declared
  conformant_ops: 0
  description: The Facets API from besot, for facets.
  name: besot Facets API
  slug: besot-com-facets-api
- baseURL: https://bestaffiliateprograms.cc/v1
  baseurl_source: declared
  description: The Networks API from besot, for networks.
  name: besot Networks API
  slug: besot-com-networks-api
- baseURL: https://thebesot.com/catalogue
  baseurl_source: declared
  conformant_ops: 2
  description: The Pieces API from besot, for pieces.
  name: besot Pieces API
  slug: besot-com-pieces-api
- baseURL: https://bestaffiliateprograms.cc/v1
  baseurl_source: declared
  description: The Programs API from besot, for programs.
  name: besot Programs API
  slug: besot-com-programs-api
- baseURL: https://thebesot.com/catalogue
  baseurl_source: declared
  description: The Search API from besot, for search.
  name: besot Search API
  slug: besot-com-search-api
- baseURL: https://bestaffiliateprograms.cc/v1
  baseurl_source: declared
  description: The Stats API from besot, for stats.
  name: besot Stats API
  slug: besot-com-stats-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/besot-com/llms/besot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/besot-com-llms.txt
- group: other
  href: https://artifacts.apis.io/besot-com/hosts/besot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/besot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/besot-com/vendors/besot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/besot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://besot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://besot.com/privacy
- group: auth
  href: https://artifacts.apis.io/besot-com/security/besot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/besot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://besot.com/
- group: commercial
  href: https://artifacts.apis.io/besot-com/terms/besot-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/besot-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/besot-com/privacy/besot-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/besot-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/besot-com/ai-preferences/besot-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/besot-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/besot-com/data-license/besot-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/besot-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://besot.com/
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: Besot is a catalog of fandom style across the resale market, indexing resale listings for clothing designed, worn, or inspired by notable people. It provides lineage and source information for each piece, offering a searchable database for fans and collectors to discover the origins of fashion items.
image: https://besot.com/opengraph-image?2ea24f03543d1884
layout: provider
modified: '2026-11-02'
name: besot
nav: Providers
network: true
overview: 'besot publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Artists API, Categories API, Collections API, and 7 more. Tagged areas include Company, Fashion, Resale, Catalog, and Fandom.


  The besot catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 25
rate_limits:
- limit_count: 0
  name: besot Rate Limits
  slug: besot-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: besot API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: besot-com-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 24.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 25
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 35.7
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: besot Authentication
  slug: besot-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: besot Domain Security
  slug: besot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search-pieces
  slug: besot-com-search-pieces
  url: https://artifacts.apis.io/besot-com/skills/besot-com-search-pieces.md
slug: besot-com
tags:
- Company
- Fashion
- Resale
- Catalog
- Fandom
- Clothing
website: https://besot.com/
---
