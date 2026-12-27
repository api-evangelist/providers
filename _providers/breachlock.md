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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.breachlock.com/compliance/vendor-assessment/
- group: agent
  href: https://artifacts.apis.io/breachlock/llms/breachlock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breachlock-llms.txt
- group: agent
  href: https://artifacts.apis.io/breachlock/well-known/breachlock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/breachlock-well-known.yml
- group: other
  href: https://artifacts.apis.io/breachlock/hosts/breachlock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/breachlock-hosts.yml
- group: other
  href: https://artifacts.apis.io/breachlock/vendors/breachlock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/breachlock-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.breachlock.com/about/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.breachlock.com/about/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.breachlock.com/resources/news/your-api-security-is-calling-you/
- group: other
  title: ''
  type: Leadership
  url: https://www.breachlock.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/breachlock/security/breachlock-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/breachlock-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/breachlock/security/breachlock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breachlock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.breachlock.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.breachlock.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.breachlock.com/schedule-a-discovery-call
- group: operate
  title: ''
  type: Support
  url: https://www.breachlock.com/about/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.breachlock.com/pricing/penetration-testing-pricing/
- group: commercial
  href: https://artifacts.apis.io/breachlock/terms/breachlock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/breachlock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/breachlock/privacy/breachlock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/breachlock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/breachlock/compliance/breachlock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/breachlock-compliance.yml
- group: other
  href: https://artifacts.apis.io/breachlock/eligibility/breachlock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/breachlock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/breachlock/ai-preferences/breachlock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/breachlock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/breachlock/data-license/breachlock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/breachlock-data-license.yml
created: '2026-10-03'
description: BreachLock provides comprehensive attack surface discovery, penetration testing, and red‑team services. Their platform offers Penetration Testing as a Service (PTaaS), continuous testing, breach‑response automation, and attack surface management solutions for enterprises seeking proactive security validation and risk reduction.
layout: provider
modified: '2026-10-03'
name: BreachLock
nav: Providers
network: true
overview: 'BreachLock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Penetration Testing, Attack Surface Management, Red Team, and Software-as-a-Service.


  BreachLock''s developer surface includes documentation, getting-started guide, support, pricing, and 18 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 22.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 23.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breachlock/breachlock-2026-11-03T122526.png
security:
- kind: domain-security
  name: BreachLock Domain Security
  slug: breachlock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: BreachLock Trust Center
  slug: breachlock-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: breachlock
tags:
- Security
- Penetration Testing
- Attack Surface Management
- Red Team
- Software-as-a-Service
website: https://www.breachlock.com/
---
