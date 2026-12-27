---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/signaturit/plans/signaturit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signaturit-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/signaturit/llms/signaturit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signaturit-llms.txt
- group: agent
  href: https://artifacts.apis.io/signaturit/well-known/signaturit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signaturit-well-known.yml
- group: other
  href: https://artifacts.apis.io/signaturit/hosts/signaturit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signaturit-hosts.yml
- group: other
  href: https://artifacts.apis.io/signaturit/vendors/signaturit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signaturit-vendors.yml
- group: build
  href: https://artifacts.apis.io/signaturit/packages/signaturit-packages.yml
  title: ''
  type: SDKs
  url: packages/signaturit-packages.yml
- group: build
  href: https://artifacts.apis.io/signaturit/packages/signaturit-packages.yml
  title: ''
  type: Packages
  url: packages/signaturit-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signaturit.com/legal-notice/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signaturit.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signaturit.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.signaturit.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.sandbox.signaturit.com/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signaturit
- group: auth
  href: https://artifacts.apis.io/signaturit/security/signaturit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signaturit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signaturit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.signaturit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.signaturit.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.signaturit.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://servicedesk-spain-latam.namirial.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://www.signaturit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signaturit.com/pricing
- group: commercial
  href: https://artifacts.apis.io/signaturit/terms/signaturit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signaturit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signaturit/eligibility/signaturit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signaturit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/signaturit/data-license/signaturit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signaturit-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/signaturit/signaturit-integration
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://signaturit.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: Signaturit Group, a Namirial Company, provides a trusted European digital transaction platform offering services such as electronic signatures, certified communications (SMS, email), digital identity verification, and e‑government solutions. The platform enables businesses to securely send, sign, and manage documents and communications, complying with European regulations and supporting a wide range of industries.
layout: provider
modified: '2026-10-21'
name: Signaturit Group, a Namirial Company
nav: Providers
network: true
overview: 'Signaturit Group, a Namirial Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Transactions, E-Signature, Identity Verification, and E-Government.


  Signaturit Group, a Namirial Company''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Signaturit Group, a Namirial Company Plans Pricing
  plan_count: 4
  slug: signaturit-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 13.3
      score: 14.1
      weight: 0.15
    base: 31.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.1
    discoverability: 53.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/signaturit/signaturit-2026-11-03T143202.png
security:
- kind: domain-security
  name: Signaturit Group, a Namirial Company Domain Security
  slug: signaturit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: signaturit
tags:
- Company
- Digital Transactions
- E-Signature
- Identity Verification
- E-Government
website: https://signaturit.com/
---
