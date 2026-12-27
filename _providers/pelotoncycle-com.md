---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/pelotoncycle-com/plans/pelotoncycle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pelotoncycle-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.onepeloton.com/security
- group: auth
  href: https://artifacts.apis.io/pelotoncycle-com/security/pelotoncycle-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pelotoncycle-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/pelotoncycle-com/well-known/pelotoncycle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pelotoncycle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pelotoncycle-com/hosts/pelotoncycle-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pelotoncycle-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/pelotoncycle-com/integrations/pelotoncycle-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pelotoncycle-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pelotoncycle-com/vendors/pelotoncycle-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pelotoncycle-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.onepeloton.com/
- group: auth
  href: https://artifacts.apis.io/pelotoncycle-com/security/pelotoncycle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pelotoncycle-com-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.onepeloton.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.onepeloton.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onepeloton.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onepeloton.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pelotoncycle
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onepeloton.com/membership
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://preferences.onepeloton.com/
coverage:
  checked: '2026-12-23'
  detail: Peloton (onepeloton.com; the pelotoncycle.com apex does not answer) links no developer, API or docs page from its site footer or sitemap, serves no llms.txt or security.txt, and its GitHub org pelotoncycle holds only forks and utility libraries with no API contract; the only external surfaces are consumer wearable syncs and a vulnerability disclosure form.
  evidence:
  - status: 0
    url: https://www.pelotoncycle.com/
  - status: 200
    url: https://www.onepeloton.com/
  - status: 200
    url: https://www.onepeloton.com/sitemap.xml
  - status: 404
    url: https://www.onepeloton.com/llms.txt
  - status: 404
    url: https://www.onepeloton.com/.well-known/security.txt
  - status: 200
    url: https://github.com/pelotoncycle
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Peloton Interactive is a connected-fitness company that sells the Peloton Bike, Bike+, Tread, Tread+ and Row+ and runs the Peloton App and All-Access Membership for live and on-demand classes, with consumer sync to Apple Health, Garmin Connect and Fitbit. Peloton publishes no public developer API, API documentation, SDK or partner integration program; its app backends are private, and the community libraries that call them are unofficial. It runs a coordinated vulnerability disclosure program and a privacy rights request portal.
layout: provider
modified: '2026-12-23'
name: Peloton
nav: Providers
network: true
overview: 'Peloton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Connected Fitness, Consumer Hardware, and Wellness.


  Peloton''s developer surface includes engineering blog, support, pricing, and 13 more developer resources.'
plans:
- name: Peloton Plans Pricing
  plan_count: 1
  slug: pelotoncycle-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Peloton Rate Limits
  slug: pelotoncycle-com-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 16.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peloton Domain Security
  slug: pelotoncycle-com-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Peloton Vulnerability Disclosure
  slug: pelotoncycle-com-vulnerability-disclosure
  summary_line: contact published
slug: pelotoncycle-com
tags:
- Company
- Fitness
- Connected Fitness
- Consumer Hardware
- Wellness
- Subscription
website: https://www.onepeloton.com/
---
