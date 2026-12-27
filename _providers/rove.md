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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rove/llms/rove-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rove-llms.txt
- group: other
  href: https://artifacts.apis.io/rove/hosts/rove-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rove-hosts.yml
- group: build
  href: https://artifacts.apis.io/rove/integrations/rove-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rove-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rove/vendors/rove-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rove-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rove.com/categories/629696-getting-started
- group: auth
  href: https://artifacts.apis.io/rove/security/rove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rove-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rove.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rove.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rove.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.rove.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rove.com/blog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rove.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Rove is a consumer travel-rewards program whose site and 70-article help center (help.rove.com/llms.txt) document only member features, with no API reference, SDK or developer signup, and the inferred api.rove.com host answers 403 to anonymous GETs.
  evidence:
  - status: 200
    url: https://www.rove.com/
  - status: 200
    url: https://help.rove.com/llms.txt
  - status: 403
    url: https://api.rove.com/
  - status: 403
    url: https://api.rove.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rove (Rove Card Inc, New York) runs Rove Miles, a consumer travel-rewards program backed by Y Combinator and General Catalyst. Members earn transferable miles on flights and hotels booked through rove.com and its iOS and Android apps, on shopping through the Rove portal and Chrome extension, and on dining, then redeem them for flights and hotels on Rove or transfer them to airline and hotel loyalty partners. Rove publishes a public help center but no developer API, SDK or partner integration program.
image: https://imagedelivery.net/ho4X17j0bdDufL-h4GdA8Q/a9682d56-ccf6-4491-c6a1-189425e61a00/public
layout: provider
modified: '2026-12-23'
name: Rove
nav: Providers
network: true
overview: 'Rove is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Loyalty, Rewards, and Airlines.


  Rove''s developer surface includes getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rove Domain Security
  slug: rove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rove
tags:
- Company
- Travel
- Loyalty
- Rewards
- Airlines
- Hotels
- Consumer
website: https://rove.com
---
