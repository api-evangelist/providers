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
- group: auth
  href: https://artifacts.apis.io/recon-advisor/well-known/recon-advisor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recon-advisor-security.txt
- group: agent
  href: https://artifacts.apis.io/recon-advisor/well-known/recon-advisor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recon-advisor-well-known.yml
- group: other
  href: https://artifacts.apis.io/recon-advisor/hosts/recon-advisor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recon-advisor-hosts.yml
- group: other
  href: https://artifacts.apis.io/recon-advisor/vendors/recon-advisor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recon-advisor-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ipacket.us/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ipacket.us/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.ipacket.us/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iPacket
- group: auth
  href: https://artifacts.apis.io/recon-advisor/security/recon-advisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recon-advisor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ipacket.us/
coverage:
  checked: '2026-11-16'
  detail: The provider’s website offers no machine‑readable API specification despite having a public site.
  evidence:
  - status: 200
    url: https://www.ipacket.us/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: iPacket Recon, offered by AutoIPacket, LLC, provides a cloud-based platform that accelerates vehicle reconditioning for automotive dealers. It offers real‑time tracking of each vehicle through every recon stage, customizable workflows, and transparent reporting to reduce downtime and increase profitability. The solution includes mobile apps for iOS and Android, sales hub extensions, and integration capabilities for dealer systems, aiming to streamline inventory management and improve dealer margins.
layout: provider
modified: '2026-11-16'
name: AutoIPacket, LLC
nav: Providers
network: true
overview: 'AutoIPacket, LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealer Tech, Vehicle Reconditioning, Software-as-a-Service, and AutoIPacket.


  AutoIPacket, LLC''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AutoIPacket, LLC Domain Security
  slug: recon-advisor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: recon-advisor
tags:
- Automotive
- Dealer Tech
- Vehicle Reconditioning
- Software-as-a-Service
- AutoIPacket
website: https://www.ipacket.us/
---
