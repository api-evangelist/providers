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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.wallix.com/company/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.wallix.com/feed/
- group: agent
  href: https://artifacts.apis.io/wallix/llms/wallix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wallix-llms.txt
- group: agent
  href: https://artifacts.apis.io/wallix/well-known/wallix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wallix-well-known.yml
- group: other
  href: https://artifacts.apis.io/wallix/hosts/wallix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wallix-hosts.yml
- group: build
  href: https://artifacts.apis.io/wallix/packages/wallix-packages.yml
  title: ''
  type: SDKs
  url: packages/wallix-packages.yml
- group: build
  href: https://artifacts.apis.io/wallix/packages/wallix-packages.yml
  title: ''
  type: Packages
  url: packages/wallix-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wallix.com/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://www.wallix.com/support-services/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wallix.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wallix
- group: auth
  href: https://artifacts.apis.io/wallix/security/wallix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wallix.com
- group: commercial
  href: https://artifacts.apis.io/wallix/terms/wallix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wallix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wallix/privacy/wallix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wallix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wallix/eligibility/wallix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wallix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wallix/data-license/wallix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wallix-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://partner.wallix.com/api/mcp
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: WALLIX provides privileged access management, identity and access governance solutions for enterprises. The company focuses on securing privileged accounts, remote access, and zero‑trust architectures across on‑premises, cloud and OT environments. Founded in France, WALLIX serves global customers in finance, healthcare, critical infrastructure and other regulated sectors, offering products such as WALLIX PAM, Privileged Remote Access, and Web Session Manager. The platform integrates with major IAM solutions and supports compliance with standards like DORA, IEC 62443, and NIS2.
image: https://www.wallix.com/wp-content/uploads/2024/03/Preview-WALLIX-logo.png
layout: provider
modified: '2026-10-06'
name: WALLIX
nav: Providers
network: true
overview: 'WALLIX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privileged Access Management, Identity, Cybersecurity, and Enterprise.


  WALLIX''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wallix/wallix-2026-10-11T133244.png
security:
- kind: domain-security
  name: WALLIX Domain Security
  slug: wallix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wallix
tags:
- Company
- Privileged Access Management
- Identity
- Cybersecurity
- Enterprise
- Cloud
website: https://www.wallix.com
---
