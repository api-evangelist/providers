---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/gogograndparent/plans/gogograndparent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gogograndparent-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gogograndparent/llms/gogograndparent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gogograndparent-llms.txt
- group: other
  href: https://artifacts.apis.io/gogograndparent/hosts/gogograndparent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gogograndparent-hosts.yml
- group: build
  href: https://artifacts.apis.io/gogograndparent/integrations/gogograndparent-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gogograndparent-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gogograndparent/vendors/gogograndparent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gogograndparent-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gogograndparent/security/gogograndparent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gogograndparent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gogograndparent.com/
- group: company
  title: ''
  type: About
  url: https://www.gogograndparent.com/about
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.gogograndparent.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gogograndparent.com/membership-plans
- group: company
  title: ''
  type: Blog
  url: https://www.gogograndparent.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.gogograndparent.com/news
- group: start
  title: ''
  type: SignUp
  url: https://www.gogograndparent.com/register/choose
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gogograndparent.com/
- group: company
  title: ''
  type: Careers
  url: https://www.gogograndparent.com/careers
- group: company
  title: ''
  type: PressKit
  url: https://www.gogograndparent.com/presskit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gogograndparent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gogograndparent.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gogograndparent
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/gogograndparent/
created: '2026-12-16'
description: 'GoGoGrandparent is a Y Combinator-backed company that helps seniors and people with disabilities access on-demand services such as rides (via Uber and Lyft), grocery and meal delivery, prescription delivery, home services and home care, without needing a smartphone: members place requests by phone call or through its app, and family members can be kept informed. It offers paid membership plans and partner programs for government, senior living and health care organizations, and operates in the United States, Canada and Australia. No public developer API or documentation was found on its site.'
image: https://cdn.prod.website-files.com/603cffd3503d7077716b1d65/628511259af9452ba652b96f_gogo-logo---phonestand---horizontal---GoGo---bold.avif
layout: provider
modified: '2026-12-16'
name: GoGoGrandparent
nav: Providers
network: true
overview: 'GoGoGrandparent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Seniors, Accessibility, Transportation, and Delivery.


  GoGoGrandparent''s developer surface includes pricing, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: GoGoGrandparent Plans Pricing
  plan_count: 3
  slug: gogograndparent-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GoGoGrandparent Domain Security
  slug: gogograndparent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gogograndparent
tags:
- Company
- Seniors
- Accessibility
- Transportation
- Delivery
- Home Services
- Elder Care
- Consumer Services
website: https://www.gogograndparent.com/
---
