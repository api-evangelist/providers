---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API provides access to healthcare commercial intelligence data as described on the pricing page.
  name: Alpha Sophia API
  slug: alpha-sophia-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/alphasophia-com/plans/alphasophia-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphasophia-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/alphasophia-com/authentication/alphasophia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphasophia-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/alphasophia-com/llms/alphasophia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphasophia-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/alphasophia-com/well-known/alphasophia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alphasophia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/alphasophia-com/hosts/alphasophia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alphasophia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/alphasophia-com/vendors/alphasophia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alphasophia-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alphasophia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alphasophia.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alphasophia.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.alphasophia.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alphasophia
- group: auth
  href: https://artifacts.apis.io/alphasophia-com/security/alphasophia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphasophia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alphasophia.com/
- group: commercial
  href: https://artifacts.apis.io/alphasophia-com/terms/alphasophia-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alphasophia-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alphasophia-com/privacy/alphasophia-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alphasophia-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/alphasophia-com/data-license/alphasophia-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alphasophia-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alphasophia/cursor-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alphasophia/claude-plugins
coverage:
  checked: '2026-11-01'
  detail: Pricing page loads content via JavaScript, no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://www.alphasophia.com/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Alpha Sophia provides a comprehensive healthcare commercial intelligence platform, offering detailed data on providers, organizations, and market insights across pharma, biotech, medtech, and related sectors. Their API enables searchable access to extensive provider profiles, procedure volumes, licensing information, and more, supporting sales, marketing, research, and investment decision-making.
image: https://www.alphasophia.com/opengraph.jpg
layout: provider
modified: '2026-11-01'
name: Alpha Sophia
nav: Providers
network: true
overview: 'Alpha Sophia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Data, Commercial Intelligence, and Platform.


  Alpha Sophia''s developer surface includes authentication, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Alpha Sophia Plans Pricing
  plan_count: 2
  slug: alphasophia-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 19.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.02
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alphasophia-com/alphasophia-com-2026-12-08T192025.png
security:
- kind: authentication
  name: Alpha Sophia Authentication
  slug: alphasophia-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alpha Sophia Domain Security
  slug: alphasophia-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alphasophia-com
tags:
- Healthcare
- Data
- Commercial Intelligence
- Platform
website: https://alphasophia.com/
---
