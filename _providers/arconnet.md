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
  url: https://www.arconnet.com/compliance
- group: auth
  href: https://artifacts.apis.io/arconnet/security/arconnet-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arconnet-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/arconnet/hosts/arconnet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arconnet-hosts.yml
- group: other
  href: https://artifacts.apis.io/arconnet/vendors/arconnet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arconnet-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.arconnet.com/portal/en/home
- group: auth
  href: https://artifacts.apis.io/arconnet/security/arconnet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arconnet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arconnet/security/arconnet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arconnet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arconnet/security/arconnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arconnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arconnet.com
created: '2026-10-03'
description: ARCON provides runtime privilege security solutions that enforce just‑in‑time and just‑enough access for users, machines, and AI agents. Their platform evaluates identity, context, policy, and risk in real time to grant minimum necessary privileges, monitor usage, and automatically revoke access. ARCON serves enterprises across banking, telecom, utilities, government, healthcare, and education, helping reduce identity risk, accelerate compliance, and simplify governance through dynamic privilege lifecycle management.
image: https://cms.arconnet.com/wp-content/uploads/2026/08/Vertical_Logo_Full_JPEG.jpg
layout: provider
modified: '2026-10-03'
name: ARCON
nav: Providers
network: true
overview: 'ARCON is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Access Control, and Enterprise.


  ARCON''s developer surface includes support and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arconnet/arconnet-2026-10-11T100209.png
security:
- kind: domain-security
  name: ARCON Domain Security
  slug: arconnet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ARCON Vulnerability Disclosure
  slug: arconnet-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ARCON Trust Center
  slug: arconnet-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
slug: arconnet
tags:
- Company
- Security
- Identity
- Access Control
- Enterprise
website: https://www.arconnet.com
---
