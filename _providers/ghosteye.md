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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/ghosteye/lifecycle/ghosteye-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ghosteye-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ghosteye/conformance/ghosteye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ghosteye-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ghosteye/well-known/ghosteye-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ghosteye-app-security.txt
- group: agent
  href: https://artifacts.apis.io/ghosteye/well-known/ghosteye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ghosteye-well-known.yml
- group: other
  href: https://artifacts.apis.io/ghosteye/hosts/ghosteye-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ghosteye-hosts.yml
- group: build
  href: https://artifacts.apis.io/ghosteye/integrations/ghosteye-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ghosteye-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ghosteye/vendors/ghosteye-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ghosteye-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://ghosteye.ai/blog/registered-joined-compliant/
- group: docs
  title: ''
  type: Documentation
  url: https://help.ghosteye.ai/
- group: auth
  href: https://artifacts.apis.io/ghosteye/security/ghosteye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ghosteye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ghosteye.ai/
- group: company
  title: ''
  type: Blog
  url: https://ghosteye.ai/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://ghosteye.ai/contact/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.ghosteye.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ghosteye.ai/
- group: build
  title: ''
  type: Integrations
  url: https://ghosteye.ai/integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ghosteye.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ghosteye.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ghosteye-security
- group: other
  title: ''
  type: X
  url: https://x.com/GhostEyeee
created: '2026-12-16'
description: GhostEye (GhostEye, Inc.) is a Y Combinator-backed security company that combines social engineering with breach and attack simulation to test people, workflows and security controls. Its platform runs impersonation campaigns and tests recovery procedures and agreed access checks to show where impersonation could lead to access. GhostEye publishes a Trust Center and a public status page; no public developer API or API documentation was found on its site.
image: https://ghosteye.ai/og-image.jpg
layout: provider
modified: '2026-12-16'
name: GhostEye
nav: Providers
network: true
overview: 'GhostEye is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Social-Engineering, Breach and Attack Simulation, and Red Teaming.


  GhostEye''s developer surface includes signup flow, documentation, engineering blog, support, and 16 more developer resources.'
plans:
- name: GhostEye Plans Pricing
  plan_count: 0
  slug: ghosteye-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: GhostEye Rate Limits
  slug: ghosteye-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 21.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.7
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GhostEye Domain Security
  slug: ghosteye-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ghosteye
tags:
- Company
- Cybersecurity
- Social-Engineering
- Breach and Attack Simulation
- Red Teaming
- Security Awareness
website: https://ghosteye.ai/
---
