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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'gRPC API (package receptor_v1, service Receptor with 8 RPCs including Verified, GetConfiguration, Discovered, Report, Notify, SetConfiguration, GetLaunchConfig and StreamReport) that custom Receptors '
  name: Trustero Receptor API
  slug: receptor-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/trustero/conventions/trustero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustero-conventions.yml
- group: start
  href: https://artifacts.apis.io/trustero/sandbox/trustero-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trustero-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/trustero/authentication/trustero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustero-authentication.yml
- group: design
  href: https://artifacts.apis.io/trustero/lifecycle/trustero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trustero-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/trustero/hosts/trustero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trustero-hosts.yml
- group: build
  href: https://artifacts.apis.io/trustero/integrations/trustero-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trustero-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trustero/vendors/trustero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trustero-vendors.yml
- group: build
  href: https://artifacts.apis.io/trustero/packages/trustero-packages.yml
  title: ''
  type: SDKs
  url: packages/trustero-packages.yml
- group: build
  href: https://artifacts.apis.io/trustero/packages/trustero-packages.yml
  title: ''
  type: Packages
  url: packages/trustero-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.trustero.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trustero.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.trustero.com/resources/blog-tags/news
- group: auth
  href: https://artifacts.apis.io/trustero/security/trustero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustero.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.trustero.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.trustero.com/resources/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.trustero.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.trustero.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.trustero.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustero.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustero.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trustero
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trustero/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Trustero/
- group: other
  title: ''
  type: Email
  url: mailto:contact@trustero.com
created: '2026-12-24'
description: Trustero is an AI-powered governance, risk and compliance (GRC) platform for security and compliance teams. Founded in 2021, it automates gap analysis, remediation, security questionnaire automation, evidence collection, continuous control monitoring, risk management, third-party risk management and trust portals across frameworks such as SOC 1/SOC 2, PCI, FedRAMP, CMMC, DORA and SOX, serving mid-market companies, enterprises and MSSPs.
image: https://cdn.prod.website-files.com/671bdf1cb3375e00e844a55e/673e84323325b57bd6e1ddd5_trustero-OG.png
layout: provider
modified: '2026-12-24'
name: Trustero
nav: Providers
network: true
overview: 'Trustero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, GRC, Security, and Artificial Intelligence.


  Trustero''s developer surface includes sandbox, authentication, support, engineering blog, signup flow, YouTube channel, and 19 more developer resources.'
plans:
- name: Trustero Plans Pricing
  plan_count: 0
  slug: trustero-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Trustero Rate Limits
  slug: trustero-rate-limits
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 41.9
    discoverability: 67.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trustero Authentication
  slug: trustero-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trustero Domain Security
  slug: trustero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trustero
tags:
- Company
- Compliance
- GRC
- Security
- Artificial Intelligence
- Risk Management
- Audit
website: https://www.trustero.com/
---
