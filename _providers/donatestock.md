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
- description: DonateStock provides a platform for donors to contribute publicly traded stock, cryptocurrency, and other assets to charitable organizations. The Help Center describes the service but no machine‑reada
  name: DonateStock API
  slug: donatestock-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/donatestock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://donatestock.com/security
- group: other
  href: https://artifacts.apis.io/donatestock/hosts/donatestock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/donatestock-hosts.yml
- group: other
  href: https://artifacts.apis.io/donatestock/vendors/donatestock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/donatestock-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.donatestock.com/en-US
- group: auth
  title: ''
  type: Security
  url: https://donatestock.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://donatestock.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://donatestock.com/press
- group: company
  title: ''
  type: Blog
  url: https://donatestock.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.donatestock.com/
- group: auth
  href: https://artifacts.apis.io/donatestock/security/donatestock-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/donatestock-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/donatestock/security/donatestock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/donatestock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/donatestock/security/donatestock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donatestock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://donatestock.com/
- group: other
  href: https://artifacts.apis.io/donatestock/privacy/donatestock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donatestock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/donatestock/compliance/donatestock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/donatestock-compliance.yml
coverage:
  checked: '2026-10-27'
  detail: The provider's Help Center contains only HTML documentation and no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://help.donatestock.com/en-US
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: DonateStock is a platform that enables donors to contribute publicly traded stock, cryptocurrency, and other assets to charitable organizations quickly and tax-efficiently. By allowing donors to avoid capital gains tax and receive larger deductions, it benefits both donors and nonprofits. The service also offers tools for financial advisors and donors to manage charitable giving, featuring a marketplace of causes, educational resources, and a secure transaction process.
image: https://donatestock.com/themes/custom/donstob/share-image.png
layout: provider
modified: '2026-10-27'
name: DonateStock
nav: Providers
network: true
overview: 'DonateStock is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Charity, Stocks, and Donations.


  DonateStock''s developer surface includes support, engineering blog, documentation, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donatestock/donatestock-2026-11-03T130928.png
security:
- kind: domain-security
  name: DonateStock Domain Security
  slug: donatestock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DonateStock Vulnerability Disclosure
  slug: donatestock-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: DonateStock Trust Center
  slug: donatestock-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: donatestock
tags:
- Company
- Finance
- Charity
- Stocks
- Donations
- Platform
website: https://donatestock.com/
---
