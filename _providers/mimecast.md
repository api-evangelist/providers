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
api_count: 1
apis:
- description: Mimecast provides email security APIs, but no machine‑readable contract was discovered.
  name: Mimecast API
  slug: mimecast-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/mimecast/vendors/mimecast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mimecast-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mimecast.com/
- group: auth
  title: ''
  type: Security
  url: https://www.mimecast.com/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/mimecast/well-known/mimecast-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mimecast-security.txt
- group: agent
  href: https://artifacts.apis.io/mimecast/well-known/mimecast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mimecast-well-known.yml
- group: other
  href: https://artifacts.apis.io/mimecast/hosts/mimecast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mimecast-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mimecast.com/legal/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mimecast.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mimecast.com/company/mimecast-trust-center/privacy-statement/
- group: start
  title: ''
  type: Login
  url: https://www.mimecast.com/login/
- group: company
  title: ''
  type: Blog
  url: https://www.mimecast.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.services.mimecast.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mimecast
- group: auth
  href: https://artifacts.apis.io/mimecast/security/mimecast-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mimecast-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mimecast/security/mimecast-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mimecast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mimecast/security/mimecast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimecast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mimecast.com
- group: commercial
  href: https://artifacts.apis.io/mimecast/terms/mimecast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mimecast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mimecast/eligibility/mimecast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mimecast-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mimecast/ai-preferences/mimecast-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mimecast-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mimecast/data-license/mimecast-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mimecast-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: Developer portal https://developer.services.mimecast.com returns 403, and no OpenAPI spec was found on api.mimecast.com.
  evidence:
  - status: 403
    url: https://developer.services.mimecast.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Mimecast provides cloud‑based email security, data loss prevention, and archiving solutions that protect organizations from phishing, malware, and targeted attacks. Their platform secures inbound, outbound, and internal communications, offering advanced threat protection, human risk management, and secure collaboration tools. Mimecast’s services help enterprises maintain compliance, ensure data continuity, and reduce the risk of cyber‑threats across email, web, and other digital channels.
image: https://assets.mimecast.com/api/public/content/fc3a222119bd49b3bfde7d2fae0f64ea?v=5a6d0fc5
layout: provider
modified: '2026-10-13'
name: Mimecast
nav: Providers
network: true
overview: 'Mimecast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Security, Cloud, Data Loss Prevention, Threat Protection, and Collaboration.


  Mimecast''s developer surface includes engineering blog, documentation, and 19 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 21.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 22.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mimecast/mimecast-2026-11-03T135604.png
security:
- kind: domain-security
  name: Mimecast Domain Security
  slug: mimecast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mimecast Vulnerability Disclosure
  slug: mimecast-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Mimecast Trust Center
  slug: mimecast-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: mimecast
tags:
- Email Security
- Cloud
- Data Loss Prevention
- Threat Protection
- Collaboration
- Company
website: https://www.mimecast.com
---
