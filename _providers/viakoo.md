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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/viakoo/integrations/viakoo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/viakoo-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/viakoo/well-known/viakoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viakoo-well-known.yml
- group: other
  href: https://artifacts.apis.io/viakoo/hosts/viakoo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viakoo-hosts.yml
- group: other
  href: https://artifacts.apis.io/viakoo/vendors/viakoo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/viakoo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/viakoo/security/viakoo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/viakoo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/viakoo/security/viakoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viakoo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.viakoo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.viakoo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.viakoo.com/access-viakoo-knowledge-base/
- group: operate
  title: ''
  type: Contact
  url: https://www.viakoo.com/company-1/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viakoo.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viakoo.com/wp-content/uploads/2026/06/VIAKOO-SERVICE-TERMS-AND-CONDITIONS-Rev-260618.pdf
- group: auth
  title: ''
  type: Security
  url: https://www.viakoo.com/responsible-disclosure-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.viakoo.com/soc-2-certification/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/viakoo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viakoo-inc-/
- group: other
  title: ''
  type: X
  url: https://twitter.com/viakoo
created: '2026-12-24'
description: Viakoo, Inc. is an enterprise IoT and OT cyber-physical security company whose Viakoo Action Platform discovers, assesses and remediates IoT, OT and physical-security devices at scale, with modules such as Device Firmware Manager, Device Password Manager, Device Certificate Manager and Service Assurance Manager, plus integrations with Armis, Forescout and Nozomi Networks. The company holds SOC 2 Type 2 certification and publishes a responsible disclosure policy.
image: https://www.viakoo.com/wp-content/uploads/2026/03/iot_devices_v4_1560x1041.jpg
layout: provider
modified: '2026-12-24'
name: Viakoo
nav: Providers
network: true
overview: 'Viakoo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT Security, OT Security, Cybersecurity, and Cyber-Physical Systems.


  Viakoo''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: Viakoo Plans Pricing
  plan_count: 0
  slug: viakoo-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Viakoo Rate Limits
  slug: viakoo-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 14.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viakoo Domain Security
  slug: viakoo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Viakoo Trust Center
  slug: viakoo-trust-center
  summary_line: ISO 27001
slug: viakoo
tags:
- Company
- IoT Security
- OT Security
- Cybersecurity
- Cyber-Physical Systems
- Device Management
- Firmware Management
- Zero Trust
website: https://www.viakoo.com/
---
