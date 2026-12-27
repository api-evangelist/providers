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
- group: agent
  href: https://artifacts.apis.io/corahealth-app/llms/corahealth-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corahealth-app-llms.txt
- group: other
  href: https://artifacts.apis.io/corahealth-app/hosts/corahealth-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corahealth-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/corahealth-app/vendors/corahealth-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corahealth-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/corahealth-app/security/corahealth-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corahealth-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corahealth.app
- group: company
  title: ''
  type: Blog
  url: https://www.corahealth.app/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.corahealth.app/press
- group: operate
  title: ''
  type: Support
  url: https://www.corahealth.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corahealth.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corahealth.app/privacy
- group: other
  title: ''
  type: Image
  url: https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/4f/5b/09/4f5b0928-08aa-7d29-d228-91fe00c10d90/Placeholder.mill/1200x630wa.jpg
coverage:
  checked: '2026-12-15'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.corahealth.app
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Cora is a personal health and fitness coaching app that helps athletes, runners, lifters, cyclists and other fitness enthusiasts create customized workout and wellness plans. The platform integrates with wearable devices, offers AI‑driven coaching, and provides resources such as glossaries, blogs, and support. Users can start with a free trial, track progress, and access personalized recommendations across multiple sports and training styles.
image: https://www.corahealth.app/og-home-2026.png
layout: provider
modified: '2026-12-14'
name: Cora
nav: Providers
network: true
overview: 'Cora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Fitness, Coaching, Wearables, and Personalization.


  Cora''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cora Domain Security
  slug: corahealth-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corahealth-app
tags:
- Health
- Fitness
- Coaching
- Wearables
- Personalization
website: https://www.corahealth.app
---
