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
- description: Panorays provides a third‑party cyber risk management platform with APIs for security posture scoring, questionnaire management, and vendor inventory.
  name: Panorays API
  slug: panorays-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/panorays/changelog/panorays-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/panorays-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://panorays.com/security/
- group: agent
  href: https://artifacts.apis.io/panorays/llms/panorays-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panorays-llms.txt
- group: other
  href: https://artifacts.apis.io/panorays/hosts/panorays-hosts.yml
  title: ''
  type: Hosts
  url: hosts/panorays-hosts.yml
- group: other
  href: https://artifacts.apis.io/panorays/vendors/panorays-vendors.yml
  title: ''
  type: Vendors
  url: vendors/panorays-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://panorays.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://panorays.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://panorays.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://panorays.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://panorays.com/resources/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://panorays.com/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://panorays.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/panorays
- group: auth
  href: https://artifacts.apis.io/panorays/security/panorays-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/panorays-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/panorays/security/panorays-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/panorays-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/panorays/security/panorays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panorays-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://panorays.com
coverage:
  detail: Main website renders via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://panorays.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Panorays provides a third‑party cyber risk management platform that helps enterprises assess, monitor, and remediate security risks across their vendor ecosystem. The solution offers automated security posture scoring, questionnaire management, attack surface monitoring, and compliance reporting, enabling risk teams to prioritize and mitigate third‑party vulnerabilities efficiently.
image: https://panorays.com/wp-content/uploads/2026/11/Panorays-meta-scaled.png
layout: provider
modified: '2026-12-18'
name: Panorays
nav: Providers
network: true
overview: 'Panorays is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Risk Management, Third Party, Software-as-a-Service, and Platform.


  Panorays'' developer surface includes changelog, pricing, documentation, engineering blog, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Panorays Domain Security
  slug: panorays-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Panorays Vulnerability Disclosure
  slug: panorays-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Panorays Trust Center
  slug: panorays-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, GDPR
slug: panorays
tags:
- Cybersecurity
- Risk Management
- Third Party
- Software-as-a-Service
- Platform
website: https://panorays.com
---
