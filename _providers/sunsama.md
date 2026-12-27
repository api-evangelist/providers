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
- description: Sunsama provides a task management and planning API documented at the Help Center. No machine‑readable contract was found; the documentation is HTML only.
  name: Sunsama API
  slug: sunsama-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sunsama/plans/sunsama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sunsama-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://help.sunsama.com/docs/security/vulnerability-disclosure-program
- group: design
  href: https://artifacts.apis.io/sunsama/conformance/sunsama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunsama-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sunsama/llms/sunsama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunsama-llms.txt
- group: auth
  href: https://artifacts.apis.io/sunsama/well-known/sunsama-sunsama-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sunsama-sunsama-security.txt
- group: auth
  href: https://artifacts.apis.io/sunsama/well-known/sunsama-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sunsama-security.txt
- group: auth
  href: https://artifacts.apis.io/sunsama/well-known/sunsama-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sunsama-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sunsama/well-known/sunsama-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sunsama-well-known.yml
- group: other
  href: https://artifacts.apis.io/sunsama/hosts/sunsama-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sunsama-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunsama/vendors/sunsama-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sunsama-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sunsama/security/sunsama-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sunsama-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sunsama/security/sunsama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunsama-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sunsama.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sunsama.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sunsama.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sunsama.com/start/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sunsama.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sunsama.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.sunsama.com/
coverage:
  checked: '2026-10-27'
  detail: Help Center pages are rendered via JavaScript, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://help.sunsama.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Sunsama provides a modern task manager, calendar, and daily planner designed to help professionals achieve work‑life balance. It integrates with popular tools like Asana, Google Calendar, and Slack, offering features such as focused daily planning, distraction‑free task management, and seamless workflow automation. Users can try a 14‑day free trial without a credit card, and the platform is praised for reducing chaos and improving productivity.
image: https://pub-f7ae218077e542729e28e6f8f45a9a40.r2.dev/images/632d75c435342c54efe7c40d_OG%20IMage.jpg
layout: provider
modified: '2026-10-27'
name: Sunsama
nav: Providers
network: true
overview: 'Sunsama is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Task Management, Calendar Integration, and Remote Work.


  Sunsama''s developer surface includes documentation, getting-started guide, pricing, engineering blog, support, and 14 more developer resources.'
plans:
- name: Sunsama Plans Pricing
  plan_count: 3
  slug: sunsama-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunsama/sunsama-2026-11-03T144023.png
security:
- kind: domain-security
  name: Sunsama Domain Security
  slug: sunsama-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sunsama Vulnerability Disclosure
  slug: sunsama-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sunsama
tags:
- Company
- Productivity
- Task Management
- Calendar Integration
- Remote Work
website: https://www.sunsama.com/
---
