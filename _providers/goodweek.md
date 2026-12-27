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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.goodweek.com/en/security
- group: auth
  href: https://artifacts.apis.io/goodweek/well-known/goodweek-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodweek-help-security.txt
- group: agent
  href: https://artifacts.apis.io/goodweek/well-known/goodweek-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodweek-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodweek/hosts/goodweek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodweek-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodweek/vendors/goodweek-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodweek-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodweek.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://help.goodweek.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.goodweek.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodweek.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.goodweek.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.goodweek.com/en/collections/19728702-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.goodweek.com/
- group: auth
  href: https://artifacts.apis.io/goodweek/security/goodweek-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/goodweek-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/goodweek/security/goodweek-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goodweek-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goodweek/security/goodweek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodweek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodweek.com
- group: commercial
  href: https://artifacts.apis.io/goodweek/terms/goodweek-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodweek-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodweek/privacy/goodweek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodweek-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodweek/compliance/goodweek-compliance.yml
  title: ''
  type: Attestations
  url: compliance/goodweek-compliance.yml
- group: other
  href: https://artifacts.apis.io/goodweek/eligibility/goodweek-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodweek-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/goodweek/data-license/goodweek-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodweek-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: The provider's documentation is a JavaScript‑rendered site with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.goodweek.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-24'
description: Goodweek provides an AI management platform that enables enterprises to securely deploy, monitor, and govern AI models across their organization. The platform offers centralized model storage, usage analytics, policy enforcement, and integration capabilities, helping teams work faster, smarter, and safer with AI. It serves various use cases from inbox filtering to financial forecasting, emphasizing visibility, control, and compliance for AI deployments.
image: https://www.goodweek.com/en/opengraph-image?a435c65ffadf7868
layout: provider
modified: '2026-10-24'
name: Goodweek
nav: Providers
network: true
overview: 'Goodweek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Platform, Governance, and Enterprise.


  Goodweek''s developer surface includes support, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 22.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodweek/goodweek-2026-11-03T132932.png
security:
- kind: domain-security
  name: Goodweek Domain Security
  slug: goodweek-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Goodweek Vulnerability Disclosure
  slug: goodweek-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Goodweek Trust Center
  slug: goodweek-trust-center
  summary_line: SOC 2, GDPR
slug: goodweek
tags:
- Company
- Artificial Intelligence
- Platform
- Governance
- Enterprise
website: https://goodweek.com
---
