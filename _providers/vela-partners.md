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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Vela Partners Agentic Access
  operation_count: 7
  slug: vela-partners-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://vela.partners
  baseurl_source: declared
  description: Long-form technical writing.
  name: Vela Partners Blog API
  slug: vela-partners-blog-api
- baseURL: https://vela.partners
  baseurl_source: declared
  description: Who Vela is, what it invests in, and how to reach it.
  name: Vela Partners Firm API
  slug: vela-partners-firm-api
- baseURL: https://vela.partners
  baseurl_source: declared
  description: Companies Vela has backed, and exits.
  name: Vela Partners Portfolio API
  slug: vela-partners-portfolio-api
- baseURL: https://vela.partners
  baseurl_source: declared
  description: Software Vela ships, most of it free or open-source.
  name: Vela Partners Products API
  slug: vela-partners-products-api
- baseURL: https://vela.partners
  baseurl_source: declared
  description: Peer-reviewed papers on quantitative venture capital.
  name: Vela Partners Research API
  slug: vela-partners-research-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/vela-partners/agentic-access/vela-partners-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vela-partners-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vela-partners/rules/vela-partners-rules.yml
  title: ''
  type: Spectral
  url: rules/vela-partners-rules.yml
- group: design
  href: https://artifacts.apis.io/vela-partners/json-ld/vela-partners-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vela-partners-context.jsonld
- group: design
  href: https://artifacts.apis.io/vela-partners/vocabulary/vela-partners-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vela-partners-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vela-partners/data-model/vela-partners-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vela-partners-data-model.yml
- group: design
  href: https://artifacts.apis.io/vela-partners/errors/vela-partners-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vela-partners-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vela-partners/conformance/vela-partners-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vela-partners-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vela-partners/llms/vela-partners-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vela-partners-llms.txt
- group: other
  href: https://artifacts.apis.io/vela-partners/hosts/vela-partners-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vela-partners-hosts.yml
- group: other
  href: https://artifacts.apis.io/vela-partners/vendors/vela-partners-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vela-partners-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vela.partners/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vela.partners/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://vela.partners/blog
- group: auth
  href: https://artifacts.apis.io/vela-partners/security/vela-partners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vela-partners-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vela.partners/
created: '2026-11-28'
description: Vela Partners is an AI-native quantitative venture capital firm that funds AI founders quickly, offering seed-stage checks of $100K–$500K with soft commitments in 2–7 days. Founded in 2017 and based in San Francisco, they focus on AI-driven startups, providing capital, mentorship, and network access to accelerate growth.
image: https://vela.partners/og-home.jpg
json_schemas:
- name: BlogList
  property_count: 2
  slug: vela-partners-blog-list
- name: BlogPost
  property_count: 9
  slug: vela-partners-blog-post
- name: FirmProfile
  property_count: 14
  slug: vela-partners-firm-profile
- name: PortfolioResponse
  property_count: 4
  slug: vela-partners-portfolio-response
- name: ResearchList
  property_count: 2
  slug: vela-partners-research-list
- name: ResearchPaper
  property_count: 10
  slug: vela-partners-research-paper
jsonld:
- class_count: 10
  name: Vela Partners Context
  property_count: 41
  slug: vela-partners-context
layout: provider
modified: '2026-11-28'
name: Vela Partners
nav: Providers
network: true
overview: 'Vela Partners publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Blog API, Firm API, Portfolio API, and 2 more. Tagged areas include Venture Capital, Artificial Intelligence, Quantitative, Seed Funding, and San Francisco.


  The Vela Partners catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vela Partners'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Vela Partners API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: vela-partners-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Vela Partners Domain Security
  slug: vela-partners-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vela-partners
tags:
- Venture Capital
- Artificial Intelligence
- Quantitative
- Seed Funding
- San Francisco
website: https://vela.partners/
---
