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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itutoronline.com/privacy
- group: auth
  href: https://artifacts.apis.io/itutoronline-com/security/itutoronline-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/itutoronline-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/itutoronline-com/llms/itutoronline-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itutoronline-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/itutoronline-com/mcp/itutoronline-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/itutoronline-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/itutoronline-com/well-known/itutoronline-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/itutoronline-com-security.txt
- group: agent
  href: https://artifacts.apis.io/itutoronline-com/well-known/itutoronline-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itutoronline-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/itutoronline-com/hosts/itutoronline-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itutoronline-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/itutoronline-com/vendors/itutoronline-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itutoronline-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://itutoronline.com/help
- group: company
  title: ''
  type: Newsroom
  url: https://itutoronline.com/press
- group: other
  title: ''
  type: Leadership
  url: https://itutoronline.com/bijles/universiteit/management
- group: auth
  href: https://artifacts.apis.io/itutoronline-com/security/itutoronline-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/itutoronline-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/itutoronline-com/security/itutoronline-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itutoronline-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itutoronline.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://itutoronline.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://itutoronline.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itutoronline.com/terms-of-service
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine‑readable contract was found on the provider's site.
  evidence:
  - status: 404
    url: https://itutoronline.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: iTutorOnline is a European online tutoring platform that connects students with verified, ID‑checked tutors across a wide range of subjects, including mathematics, sciences, languages, and computer science. Founded by Louis Vanhove in 2022, the service offers a free 30‑minute trial lesson, transparent pricing, and interactive tools for remote learning. The platform emphasizes safety, with a focus on data protection and tutor verification, and serves users primarily in Belgium and other EU countries.
image: https://itutoronline.com/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at itutoronline.com.
  name: iTutorOnline MCP Server
  slug: itutoronline-com-mcp-yml
modified: '2026-11-12'
name: iTutorOnline
nav: Providers
network: true
overview: 'iTutorOnline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Tutoring, Europe, E-Learning, and Marketplace.


  iTutorOnline''s developer surface includes support, pricing, engineering blog, and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 18.4
      score: 21.9
      weight: 0.15
    base: 14.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 71.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itutoronline-com/itutoronline-com-2026-12-08T221436.png
security:
- kind: domain-security
  name: iTutorOnline Domain Security
  slug: itutoronline-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: iTutorOnline Vulnerability Disclosure
  slug: itutoronline-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: itutoronline-com
tags:
- Education
- Tutoring
- Europe
- E-Learning
- Marketplace
website: https://itutoronline.com/
---
