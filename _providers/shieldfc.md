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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/shieldfc/llms/shieldfc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shieldfc-llms.txt
- group: operate
  href: https://artifacts.apis.io/shieldfc/changelog/shieldfc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shieldfc-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.shieldfc.com/security/
- group: design
  href: https://artifacts.apis.io/shieldfc/conformance/shieldfc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shieldfc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shieldfc/well-known/shieldfc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shieldfc-well-known.yml
- group: other
  href: https://artifacts.apis.io/shieldfc/hosts/shieldfc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shieldfc-hosts.yml
- group: other
  href: https://artifacts.apis.io/shieldfc/vendors/shieldfc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shieldfc-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.shieldfc.com/resources/guides/
- group: company
  title: ''
  type: Website
  url: https://www.shieldfc.com/
- group: auth
  href: https://artifacts.apis.io/shieldfc/security/shieldfc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shieldfc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shieldfc/security/shieldfc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shieldfc-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.shieldfc.com/resources/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.shieldfc.com/resources/news/
- group: operate
  title: ''
  type: HelpCenter
  url: https://kb.shieldfc.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shieldfc.com/about-us/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.shieldfc.com/security
- group: company
  title: ''
  type: About
  url: https://www.shieldfc.com/about-us/
- group: company
  title: ''
  type: Careers
  url: https://www.shieldfc.com/about-us/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.shieldfc.com/demo/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shieldcommunicationcompliance/
created: '2026-12-21'
description: Shield (ShieldFC, shieldfc.com) builds an eComms surveillance and communications compliance platform for financial services. Its end-to-end platform covers a Communications Hub, Data Hub, Proactive Supervision and Shield eDiscovery, with solutions for surveillance, supervision, records management, compliance discovery and control-room monitoring, helping compliance teams capture, archive and review digital communications for risk and regulatory obligations.
image: https://www.shieldfc.com/wp-content/uploads/2023/08/website-launch-image-1024x683.png
layout: provider
modified: '2026-12-24'
name: Shield
nav: Providers
network: true
overview: 'Shield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Financial Services, Communications Surveillance, and eDiscovery.


  Shield''s developer surface includes changelog, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Shield Plans Pricing
  plan_count: 0
  slug: shieldfc-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Shield Rate Limits
  slug: shieldfc-rate-limits
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shield Domain Security
  slug: shieldfc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Shield Trust Center
  slug: shieldfc-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: shieldfc
tags:
- Company
- Compliance
- Financial Services
- Communications Surveillance
- eDiscovery
- Archiving
- RegTech
- Supervision
website: https://www.shieldfc.com/
---
