---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fanstake/plans/fanstake-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fanstake-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://fanstake.com/.well-known/vulnerability-disclosure-policy.txt
- group: auth
  href: https://artifacts.apis.io/fanstake/well-known/fanstake-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fanstake-security.txt
- group: agent
  href: https://artifacts.apis.io/fanstake/well-known/fanstake-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fanstake-well-known.yml
- group: other
  href: https://artifacts.apis.io/fanstake/hosts/fanstake-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fanstake-hosts.yml
- group: other
  href: https://artifacts.apis.io/fanstake/vendors/fanstake-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fanstake-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://fanstake.com/media/read?url=https%3A%2F%2Fwww.espn.com%2Fcollege-football%2Fstory%2F_%2Fid%2F50792906%2Fgeorgia-tech-hires-toledo-cris-reisert-new-oc&title=Georgia+Tech+hires+Toledo%27s+Reisert+as+offensive+coordinator&from=home
- group: auth
  href: https://artifacts.apis.io/fanstake/security/fanstake-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fanstake-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fanstake/security/fanstake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fanstake-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fanstake.com
- group: company
  title: ''
  type: About
  url: https://fanstake.com/about
- group: operate
  title: ''
  type: Support
  url: https://help.fanstake.com/
- group: operate
  title: ''
  type: Contact
  url: https://fanstake.com/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fanstake.com/
- group: start
  title: ''
  type: SignUp
  url: https://fanstake.com/join
- group: start
  title: ''
  type: Login
  url: https://fanstake.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fanstake.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fanstake.com/privacy-policy
created: '2026-12-16'
description: 'Fanstake (Fanstake, Inc.) builds a competitive college sports app where fans play off the field to fund their team on it: Pick''Ems, Rivals, brackets, Takes, Polls, Rankings, Ratings and Predictions, with every play earning points for the fan and their school. Its stated aim is to let fans, not donors, drive where brand money goes in college athletics. The site also publishes live college football and basketball scores and rankings. No public developer API or API documentation is published. Backed by Susa Ventures (harvested from a VC portfolio listing).'
image: https://fanstake.com/opengraph/fallback.png?v=2
layout: provider
modified: '2026-12-16'
name: Fanstake
nav: Providers
network: true
overview: 'Fanstake is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, College Sports, Fan Engagement, and Consumer App.


  Fanstake''s developer surface includes support, signup flow, and 16 more developer resources.'
plans:
- name: Fanstake Plans Pricing
  plan_count: 1
  slug: fanstake-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 18.4
      score: 19.9
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.5
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fanstake Domain Security
  slug: fanstake-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fanstake Vulnerability Disclosure
  slug: fanstake-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fanstake
tags:
- Company
- Sports
- College Sports
- Fan Engagement
- Consumer App
- Predictions
- Gaming
website: https://fanstake.com
---
