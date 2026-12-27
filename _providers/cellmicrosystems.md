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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cellmicrosystems/hosts/cellmicrosystems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellmicrosystems-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cellmicrosystems.com/clonechallenge/termsandconditions/
- group: operate
  title: ''
  type: Support
  url: https://cellmicrosystems.com/contact-us/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cellmicrosystems.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://cellmicrosystems.com/about-us/news
- group: other
  title: ''
  type: Leadership
  url: https://cellmicrosystems.com/about-us/leadership
- group: company
  title: ''
  type: Blog
  url: https://cellmicrosystems.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cellmicrosystems
- group: auth
  href: https://artifacts.apis.io/cellmicrosystems/security/cellmicrosystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellmicrosystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cellmicrosystems.com
- group: commercial
  href: https://artifacts.apis.io/cellmicrosystems/terms/cellmicrosystems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cellmicrosystems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cellmicrosystems/privacy/cellmicrosystems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cellmicrosystems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cellmicrosystems/eligibility/cellmicrosystems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cellmicrosystems-eligibility.yml
coverage:
  checked: '2026-10-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://cellmicrosystems.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cellmicrosystems develops innovative tools for single‑cell biology, offering platforms for imaging, sorting, and isolating individual cells and colonies. Their products support CRISPR gene editing, cancer research, stem‑cell studies, immunology and neurobiology, serving academic and biotech labs worldwide. The company provides detailed product information, application notes, and a blog with scientific content.
image: https://cellmicrosystems.com/wp-content/uploads/2016/10/Array-close-up-e1476822107719.jpg
layout: provider
modified: '2026-10-07'
name: Cellmicrosystems
nav: Providers
network: true
overview: 'Cellmicrosystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Single Cell, Research, and Instruments.


  Cellmicrosystems'' developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cellmicrosystems/cellmicrosystems-2026-11-03T123622.png
security:
- kind: domain-security
  name: Cellmicrosystems Domain Security
  slug: cellmicrosystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cellmicrosystems
tags:
- Company
- Biotechnology
- Single Cell
- Research
- Instruments
website: https://cellmicrosystems.com
---
