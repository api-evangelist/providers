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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Octane provides a partner API for dealer integrations, documented on the Dealer Portal but not publicly accessible.
  name: Dealer API
  slug: dealer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/octane-lending/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/octane-lending/hosts/octane-lending-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octane-lending-hosts.yml
- group: other
  href: https://artifacts.apis.io/octane-lending/vendors/octane-lending-vendors.yml
  title: ''
  type: Vendors
  url: vendors/octane-lending-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://octane.co/o/who-we-are/team/
- group: company
  title: ''
  type: BlogRSS
  url: https://octane.co/o/feed/
- group: auth
  href: https://artifacts.apis.io/octane-lending/security/octane-lending-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octane-lending-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octane.co/o/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/octane-lending_stock/
- group: company
  title: ''
  type: Blog
  url: https://octane.co/o/blog/
- group: company
  title: ''
  type: Press
  url: https://octane.co/o/press/
- group: operate
  title: ''
  type: Support
  url: https://octane.co/o/who-we-are/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://octane.co/o/who-we-are/help-faq/
- group: start
  title: ''
  type: SignUp
  url: https://octane.co/o/dealer-signup/
- group: start
  title: ''
  type: Login
  url: https://dealer.octane.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octane.co/o/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octane.co/o/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OctaneLending
- group: commercial
  href: https://artifacts.apis.io/octane-lending/terms/octane-lending-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/octane-lending-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/octane-lending/privacy/octane-lending-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/octane-lending-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/octane-lending/eligibility/octane-lending-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/octane-lending-eligibility.yml
coverage:
  checked: '2026-08-04'
  detail: Octane markets DMS integrations (AppOne, Ekho) but publishes no developer host at all — developer/docs/api.octane.co do not resolve — and the only reachable API host, los.octane.co (the Dealer Portal's API_BASE_URL, read from https://dealer.octane.co/config.js), 302s straight to the authenticated dealer portal, with partner API credentials coordinated one-to-one by an Octane account manager.
  evidence:
  - status: 302
    url: https://los.octane.co/
  - status: 404
    url: https://los.octane.co/openapi.json
  - status: 403
    url: https://dealer.octane.co/openapi.json
  - status: 404
    url: https://octane.co/.well-known/agent-card.json
  - status: 200
    url: https://ekho.com/integration/octane-lending/
  reason: partner-login
  state: gated
created: '2026-08-04'
description: Octane (Octane Lending, Inc.) is a New York City fintech founded in 2014 that makes powersports, outdoor power equipment and recreational-vehicle financing as simple as paying cash. It runs an end-to-end digital lending platform — instant soft-pull prequalification for consumers, real-time credit decisioning and eContracting through its in-house lender Roadrunner Financial, Inc., and loan servicing — connecting more than 4,000 dealer partners and 30-plus OEMs with prime through non-prime buyers. Its Dealer Portal 2.0 and dealer-management-system integrations (AppOne, Ekho and similar DMS platforms) submit credit applications and return decisions over a partner API whose credentials are coordinated privately by Octane account managers; Octane publishes no public developer portal, API documentation or machine-readable specification.
image: https://octane.co/o/wp-content/uploads/2019/11/octane-sq-blue.png
layout: provider
modified: '2026-10-06'
name: Octane Lending
nav: Providers
network: true
overview: 'Octane Lending is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Consumer Finance, and Power-Sports.


  Octane Lending''s developer surface includes engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 17.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 16.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/octane-lending/octane-lending-2026-08-07T185931.png
security:
- kind: domain-security
  name: Octane Lending Domain Security
  slug: octane-lending-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: octane-lending
tags:
- Company
- Financial Services
- Lending
- Consumer Finance
- Power-Sports
- Fintech
- Loan Origination
- Dealer Software
website: https://octane.co/o/
---
