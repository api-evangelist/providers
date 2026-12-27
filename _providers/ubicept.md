---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: quarter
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Password-protected Ubicept Customer Portal (a super.so/Notion site) whose public sitemap lists release pages for the Ubicept Toolkit, the Frame Fusion API (0.3.0, 0.4.0) and the UPF API (0.6.0, 0.6.1,
  name: Ubicept Customer Portal
  slug: ubicept-customer-portal
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/ubicept/cli/ubicept-cli.yml
  title: ''
  type: CLI
  url: cli/ubicept-cli.yml
- group: agent
  href: https://artifacts.apis.io/ubicept/well-known/ubicept-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ubicept-well-known.yml
- group: other
  href: https://artifacts.apis.io/ubicept/hosts/ubicept-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ubicept-hosts.yml
- group: other
  href: https://artifacts.apis.io/ubicept/vendors/ubicept-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ubicept-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ubicept/security/ubicept-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubicept-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ubicept.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ubicept.com/blog
- group: company
  title: ''
  type: About
  url: https://www.ubicept.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.ubicept.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.ubicept.com/careers
- group: operate
  title: ''
  type: Support
  url: https://www.ubicept.com/book-demo
- group: commercial
  title: ''
  type: Legal
  url: https://www.ubicept.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/23889042
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/23889042
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ubicept
coverage:
  checked: '2026-12-24'
  detail: portal.ubicept.com, the only place Ubicept documents its Frame Fusion API, UPF API and Toolkit releases, serves a super.so password-protection page titled "Ubicept Customer Portal" at its root and docs pages, and its sitemap-listed API pages return 404 to anonymous readers; www.ubicept.com mentions no API or SDK reference.
  evidence:
  - status: 200
    url: https://portal.ubicept.com/
  - status: 200
    url: https://portal.ubicept.com/ubicept-toolkit-gui-user-documentation
  - status: 404
    url: https://portal.ubicept.com/frame-fusion-api-040
  - status: 404
    url: https://portal.ubicept.com/upf-api-v061
  - status: 200
    url: https://portal.ubicept.com/sitemap.xml
  reason: customer-only-docs
  state: gated
created: '2026-12-24'
description: Ubicept, Inc. develops single-photon imaging and perception technology, with smart processing that makes SPAD (single-photon avalanche diode) image sensors practical for computer vision beyond the limits of conventional cameras. Founded by scientists and entrepreneurs from MIT and UW-Madison and based in Boston, Massachusetts and Madison, Wisconsin, it offers a SPAD evaluation kit and software toolkits for SPAD and CMOS cameras for automotive, manufacturing, robotics and security applications. No public developer API or API documentation is published on its site.
image: https://cdn.prod.website-files.com/665dcd9b927826d5caa21a99/665dda6488ab52b30765ea17_ubicept_icon_256.svg
layout: provider
modified: '2026-12-24'
name: Ubicept
nav: Providers
network: true
overview: 'Ubicept is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Computer Vision, Imaging, SPAD Sensors, and Single-Photon Imaging.


  Ubicept''s developer surface includes CLI, engineering blog, support, legal docs, and 11 more developer resources.'
plans:
- name: Ubicept Plans Pricing
  plan_count: 0
  slug: ubicept-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Ubicept Rate Limits
  slug: ubicept-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ubicept Domain Security
  slug: ubicept-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ubicept
tags:
- Company
- Computer Vision
- Imaging
- SPAD Sensors
- Single-Photon Imaging
- Perception
- Hardware
website: https://www.ubicept.com/
---
