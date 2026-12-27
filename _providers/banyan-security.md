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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sonicwall.com/
- group: agent
  href: https://artifacts.apis.io/banyan-security/well-known/banyan-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banyan-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/banyan-security/hosts/banyan-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banyan-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/banyan-security/vendors/banyan-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banyan-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/banyan-security/packages/banyan-security-packages.yml
  title: ''
  type: SDKs
  url: packages/banyan-security-packages.yml
- group: build
  href: https://artifacts.apis.io/banyan-security/packages/banyan-security-packages.yml
  title: ''
  type: Packages
  url: packages/banyan-security-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sonicwall
- group: auth
  href: https://artifacts.apis.io/banyan-security/security/banyan-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/banyan-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/banyan-security/security/banyan-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banyan-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonicwall.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sonicwall.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.sonicwall.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.sonicwall.com/partner
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sonicwall.com/pricing
coverage:
  checked: '2026-09-27'
  detail: SonicWall documentation pages are rendered via JavaScript, preventing machine‑readable contract extraction.
  evidence:
  - status: 200
    url: https://www.sonicwall.com/resources
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Banyan Security, now part of SonicWall, provides zero‑trust security solutions that enable secure access to applications and data across hybrid environments. Acquired by SonicWall in 2024, the company’s technology integrates with SonicWall’s next‑generation firewalls to deliver granular, identity‑based controls, secure remote access, and continuous risk assessment for enterprises.
image: https://images-cms.sonicwall.com/v3/assets/blt281ecbfc2563bf9b/bltb535eb0fa055c26a/6814e81f2ac67ca901667c2a/SonicWall-Home-Social-Share-Facebook-OG.png
layout: provider
modified: '2026-09-27'
name: Banyan Security
nav: Providers
network: true
overview: 'Banyan Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Zero Trust, Networks, and Software-as-a-Service.


  Banyan Security''s developer surface includes engineering blog, documentation, support, pricing, and 10 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/banyan-security/banyan-security-2026-10-11T101537.png
security:
- kind: domain-security
  name: Banyan Security Domain Security
  slug: banyan-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Banyan Security Trust Center
  slug: banyan-security-trust-center
  summary_line: SOC 2, FIPS 140
slug: banyan-security
tags:
- Company
- Security
- Zero Trust
- Networks
- Software-as-a-Service
website: https://www.sonicwall.com/
---
