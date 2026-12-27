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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/waylandadditive/vendors/waylandadditive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waylandadditive-vendors.yml
- group: agent
  href: https://artifacts.apis.io/waylandadditive/well-known/waylandadditive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waylandadditive-well-known.yml
- group: other
  href: https://artifacts.apis.io/waylandadditive/hosts/waylandadditive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waylandadditive-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.waylandadditive.com/resources/news
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teamtailor.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Waylandadditive
- group: auth
  href: https://artifacts.apis.io/waylandadditive/security/waylandadditive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waylandadditive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.waylandadditive.com/
- group: operate
  title: ''
  type: Support
  url: https://www.waylandadditive.com/contact
- group: other
  title: ''
  type: Resources
  url: https://www.waylandadditive.com/resources
- group: company
  title: ''
  type: About
  url: https://www.waylandadditive.com/company
- group: company
  title: ''
  type: Careers
  url: https://waylandadditive.teamtailor.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wayland-additive
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.waylandadditive.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waylandadditive.com/privacy-policy
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/waylandadditive
coverage:
  checked: '2026-12-24'
  detail: Wayland Additive sells NeuBeam eBeam metal AM machines (Calibur3) and its site links no API, developer docs or contract; /openapi.json, /swagger.json and /api-docs on www.waylandadditive.com 404, api.waylandadditive.com does not resolve, and support.waylandadditive.com is a HaloPSA helpdesk tenant (CNAME waylandadditive.halopsa.com), not an API of its own.
  evidence:
  - status: 200
    url: https://www.waylandadditive.com/
  - status: 404
    url: https://www.waylandadditive.com/openapi.json
  - status: 404
    url: https://www.waylandadditive.com/swagger.json
  - status: 404
    url: https://www.waylandadditive.com/api-docs
  - status: 200
    url: https://support.waylandadditive.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wayland Additive Limited (company number 11978407, registered in England, based in Huddersfield) develops metal additive manufacturing technology. Its NeuBeam® process is an eBeam powder bed fusion approach that neutralises the electron beam to give greater flexibility than laser-based AM, and it is delivered on the Calibur3® metal AM production system for building larger parts from a broader range of materials. Surfaced via the API Evangelist secondary-market harvest; no public API, developer portal or documentation was found on its website.
image: https://www.waylandadditive.com/images/logo-wayland-additive.png
layout: provider
modified: '2026-12-24'
name: Wayland Additive
nav: Providers
network: true
overview: 'Wayland Additive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Metal AM, Electron Beam, and Manufacturing.


  Wayland Additive''s developer surface includes documentation, support, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 4.8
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wayland Additive Domain Security
  slug: waylandadditive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: waylandadditive
tags:
- Company
- 3D Printing
- Metal AM
- Electron Beam
- Manufacturing
- Industrial Machinery
website: https://www.waylandadditive.com/
---
