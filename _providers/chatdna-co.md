---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/chatdna-co/plans/chatdna-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatdna-co-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/chatdna-co/hosts/chatdna-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatdna-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/chatdna-co/vendors/chatdna-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatdna-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chatdna-co/security/chatdna-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatdna-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chatdna.co/
- group: start
  title: ''
  type: SignUp
  url: https://app.ChatDNA.co/signup
- group: start
  title: ''
  type: Login
  url: https://app.ChatDNA.co/login
created: '2026-11-03'
description: ChatDNA (ChatDNA.co) is a consumer genetics service that turns a person's DNA data into an interactive AI chat experience. Users import raw DNA files from services such as 23andMe, AncestryDNA, MyHeritageDNA, FamilyTreeDNA and LivingDNA, or have their DNA sequenced through ChatDNA's partner lab, then ask questions about health, nutrition, fitness and wellness and receive plain-English answers based on their genetic markers. The site describes privacy-focused analysis in which the AI accesses only the specific genes needed to answer a question. Plans are sold as monthly DNA Import and DNA Sequencing subscriptions. Listed in the API Evangelist network from the MCP registry harvest; no public developer API or documentation was found on its site.
image: https://www.chatdna.co/favicon.ico
layout: provider
modified: '2026-11-03'
name: ChatDNA
nav: Providers
network: true
overview: 'ChatDNA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genetics, DNA, Artificial Intelligence, and Health.


  ChatDNA''s developer surface includes signup flow and 6 more developer resources.'
plans:
- name: ChatDNA Plans Pricing
  plan_count: 2
  slug: chatdna-co-plans-pricing
random_paper: 18
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chatdna-co/chatdna-co-2026-12-08T195836.png
security:
- kind: domain-security
  name: ChatDNA Domain Security
  slug: chatdna-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chatdna-co
tags:
- Company
- Genetics
- DNA
- Artificial Intelligence
- Health
- Wellness
- Nutrition
- Consumer
website: https://www.chatdna.co/
---
