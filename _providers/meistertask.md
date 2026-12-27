---
access_model:
  confidence: high
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/meistertask/mcp/meistertask-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/meistertask-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/meistertask/rate-limits/meistertask-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meistertask-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meistertask/plans/meistertask-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meistertask-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meistertask/conventions/meistertask-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meistertask-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.meistertask.com/pages/pt/security
- group: auth
  href: https://artifacts.apis.io/meistertask/authentication/meistertask-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meistertask-authentication.yml
- group: design
  href: https://artifacts.apis.io/meistertask/conformance/meistertask-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meistertask-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meistertask/llms/meistertask-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meistertask-llms.txt
- group: auth
  href: https://artifacts.apis.io/meistertask/well-known/meistertask-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meistertask-www-security.txt
- group: auth
  href: https://artifacts.apis.io/meistertask/well-known/meistertask-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meistertask-security.txt
- group: agent
  href: https://artifacts.apis.io/meistertask/well-known/meistertask-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meistertask-well-known.yml
- group: other
  href: https://artifacts.apis.io/meistertask/hosts/meistertask-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meistertask-hosts.yml
- group: other
  href: https://artifacts.apis.io/meistertask/vendors/meistertask-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meistertask-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meistertask.com/pages/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.meistertask.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.meistertask.com/
- group: auth
  title: ''
  type: Security
  url: https://www.meistertask.com/pages/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meistertask.com/pages/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.meistertask.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.meistertask.com/
- group: auth
  href: https://artifacts.apis.io/meistertask/security/meistertask-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/meistertask-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/meistertask/security/meistertask-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meistertask-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meistertask/security/meistertask-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meistertask-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meistertask.com
- group: other
  href: https://artifacts.apis.io/meistertask/privacy/meistertask-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meistertask-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meistertask/compliance/meistertask-compliance.yml
  title: ''
  type: Attestations
  url: compliance/meistertask-compliance.yml
coverage:
  checked: '2026-10-14'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://developers.meistertask.com/reference/authentication.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: MeisterTask is a secure work management SaaS platform that helps teams organize tasks, projects, and collaboration in a visual board format. It offers features such as task tracking, knowledge base, reporting, time tracking, and integrations, targeting productivity and agile workflows for businesses of all sizes. The service is GDPR compliant, EU‑based, and trusted by thousands of companies worldwide.
image: https://a.storyblok.com/f/289344/1200x631/472173adb4/mt_default-sharing-image_1200x630_en.png
layout: provider
modified: '2026-10-14'
name: MeisterTask
nav: Providers
network: true
overview: 'MeisterTask is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Project Management, Collaboration, and Productivity.


  MeisterTask''s developer surface includes authentication, support, engineering blog, documentation, and 22 more developer resources.'
plans:
- name: MeisterTask Plans Pricing
  plan_count: 4
  slug: meistertask-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: MeisterTask Rate Limits
  slug: meistertask-rate-limits
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 32.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.42
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.0
    catalog_earned_first_party: 20.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 42.9
  previous_composite: 35.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meistertask/meistertask-2026-11-03T135443.png
security:
- kind: authentication
  name: MeisterTask Authentication
  slug: meistertask-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MeisterTask Domain Security
  slug: meistertask-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MeisterTask Vulnerability Disclosure
  slug: meistertask-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MeisterTask Trust Center
  slug: meistertask-trust-center
  summary_line: ISO 27001, GDPR
slug: meistertask
tags:
- Company
- Software-as-a-Service
- Project Management
- Collaboration
- Productivity
website: https://www.meistertask.com
---
