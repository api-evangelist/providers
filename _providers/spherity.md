---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API of CARO, Spherity's credentialing service for US DSCSA Authorized Trading Partner (ATP) verification. Credential Issuer endpoints issue verifiable credentials, create presentations, read onbo
  name: CARO API
  slug: caro-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/spherity/rate-limits/spherity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spherity-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spherity/conventions/spherity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spherity-conventions.yml
- group: start
  href: https://artifacts.apis.io/spherity/sandbox/spherity-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spherity-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/spherity/authentication/spherity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spherity-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.caro.vc/
- group: design
  href: https://artifacts.apis.io/spherity/lifecycle/spherity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spherity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spherity/errors/spherity-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/spherity-error-codes.yml
- group: design
  href: https://artifacts.apis.io/spherity/conformance/spherity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spherity-conformance.yml
- group: other
  href: https://artifacts.apis.io/spherity/hosts/spherity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spherity-hosts.yml
- group: build
  href: https://artifacts.apis.io/spherity/integrations/spherity-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/spherity-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spherity/vendors/spherity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spherity-vendors.yml
- group: build
  href: https://artifacts.apis.io/spherity/packages/spherity-packages.yml
  title: ''
  type: SDKs
  url: packages/spherity-packages.yml
- group: build
  href: https://artifacts.apis.io/spherity/packages/spherity-packages.yml
  title: ''
  type: Packages
  url: packages/spherity-packages.yml
- group: auth
  href: https://artifacts.apis.io/spherity/security/spherity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spherity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spherity.com/
- group: company
  title: ''
  type: About
  url: https://www.spherity.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://oid.spherity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.spherity.com/newsroom
- group: other
  title: ''
  type: RSSFeed
  url: https://www.spherity.com/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://www.spherity.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spherity
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spherity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spherity.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spherity
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SpherityOfficial
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spherity/spherity-research
created: '2026-12-01'
description: Spherity GmbH, founded in 2017, builds decentralized digital identity and compliance solutions for enterprises in regulated supply chains. Its products include CARO, a credentialing service for US Drug Supply Chain Security Act (DSCSA) compliance in pharmaceutical distribution (listed on the SAP Store); VERA for Digital Product Passports; and work on the European Business Wallet, agentic trust and organisational identity (OID) credentials. These follow Self-Sovereign Identity and EU Digital Identity (EUDI) Wallet principles, using issuer, holder and verifier roles.
image: https://www.spherity.com/og-default.jpg
layout: provider
modified: '2026-12-01'
name: Spherity
nav: Providers
network: true
overview: 'Spherity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Identity, Decentralized Identity, Verifiable Credentials, and Compliance.


  Spherity''s developer surface includes sandbox, authentication, documentation, engineering blog, support, YouTube channel, and 20 more developer resources.'
plans:
- name: Spherity Plans Pricing
  plan_count: 0
  slug: spherity-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Spherity Rate Limits
  slug: spherity-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 28.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 66.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Spherity Authentication
  slug: spherity-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Spherity Domain Security
  slug: spherity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spherity
tags:
- Company
- Digital Identity
- Decentralized Identity
- Verifiable Credentials
- Compliance
- DSCSA
- Digital Product Passport
- Supply Chain
- Pharmaceuticals
website: https://www.spherity.com/
---
