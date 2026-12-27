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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented on the Talent Summoner website, but no machine‑readable contract was found.
  name: Talent Summoner API
  slug: talent-summoner-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/talentsummoner-com/plans/talentsummoner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talentsummoner-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/talentsummoner-com/changelog/talentsummoner-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/talentsummoner-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/talentsummoner-com/security/talentsummoner-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/talentsummoner-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/talentsummoner-com/llms/talentsummoner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talentsummoner-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/talentsummoner-com/well-known/talentsummoner-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/talentsummoner-com-security.txt
- group: agent
  href: https://artifacts.apis.io/talentsummoner-com/well-known/talentsummoner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talentsummoner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/talentsummoner-com/hosts/talentsummoner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talentsummoner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/talentsummoner-com/vendors/talentsummoner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talentsummoner-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://talentsummoner.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talentsummoner.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://talentsummoner.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://talentsummoner.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://talentsummoner.com/blog
- group: auth
  href: https://artifacts.apis.io/talentsummoner-com/security/talentsummoner-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/talentsummoner-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/talentsummoner-com/security/talentsummoner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talentsummoner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talentsummoner.com/
coverage:
  checked: '2026-11-26'
  detail: Docs are served as a JavaScript‑rendered site with no static spec files, preventing machine‑readable discovery.
  evidence:
  - status: 200
    url: https://talentsummoner.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Talent Summoner is an AI‑powered hiring platform that helps companies find, rank, and reach top talent quickly. Using advanced AI matching, it streamlines candidate sourcing, ranking, and outreach, enabling hiring teams to fill positions in days rather than weeks. The service offers features such as talent discovery, automated ranking, personalized outreach, and analytics to improve recruitment efficiency.
image: https://talentsummoner.com/en/opengraph-image-1g8pa8/og?5f8871d63f93ea6a
layout: provider
modified: '2026-11-26'
name: Talent Summoner
nav: Providers
network: true
overview: 'Talent Summoner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Hiring, Recruiting, Talent, and Platform.


  Talent Summoner''s developer surface includes changelog, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Talent Summoner Plans Pricing
  plan_count: 4
  slug: talentsummoner-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 21.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 21.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talent Summoner Domain Security
  slug: talentsummoner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Talent Summoner Vulnerability Disclosure
  slug: talentsummoner-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: talentsummoner-com
tags:
- Artificial Intelligence
- Hiring
- Recruiting
- Talent
- Platform
website: https://talentsummoner.com/
---
