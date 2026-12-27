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
  href: https://artifacts.apis.io/joinchief-com/hosts/joinchief-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joinchief-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/joinchief-com/vendors/joinchief-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joinchief-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chief.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chief.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://chief.com/press
- group: other
  title: ''
  type: Leadership
  url: https://chief.com/articles/leadership
- group: auth
  href: https://artifacts.apis.io/joinchief-com/security/joinchief-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinchief-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.joinchief.com/
- group: commercial
  href: https://artifacts.apis.io/joinchief-com/terms/joinchief-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/joinchief-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/joinchief-com/privacy/joinchief-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joinchief-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/joinchief-com/eligibility/joinchief-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/joinchief-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/joinchief-com/data-license/joinchief-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/joinchief-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.joinchief.com/
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Chief provides a membership and community platform empowering senior women leaders with tools, network, and space to conduct business, drive change, and lead. The service fosters connections, resources, and events aimed at amplifying women's power in professional environments, offering curated content, mentorship, and collaborative opportunities across industries.
image: https://cdn.sanity.io/images/xcsyo6gw/production/c4e53c537d9269d685eb0d20fdd42ec4324fb2cb-1000x1000.png
layout: provider
modified: '2026-10-22'
name: Chief
nav: Providers
network: true
overview: Chief is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Membership, Community, Women Leadership, and Platform.
random_paper: 27
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joinchief-com/joinchief-com-2026-11-03T134211.png
security:
- kind: domain-security
  name: Chief Domain Security
  slug: joinchief-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joinchief-com
tags:
- Company
- Membership
- Community
- Women Leadership
- Platform
website: http://www.joinchief.com/
---
