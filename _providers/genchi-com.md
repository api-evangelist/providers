---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/genchi-com/plans/genchi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genchi-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/genchi-com/llms/genchi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genchi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/genchi-com/well-known/genchi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genchi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/genchi-com/hosts/genchi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genchi-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genchi.com/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genchi.com/privacy-policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://genchi.com/pricing.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genchi-software
- group: start
  title: ''
  type: GettingStarted
  url: https://www.genchi.com/getting_started.html
- group: auth
  href: https://artifacts.apis.io/genchi-com/security/genchi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genchi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genchi.com/
coverage:
  checked: '2026-11-09'
  detail: Genchi.com provides a SaaS product but offers no public API documentation or developer program.
  evidence:
  - status: 200
    url: https://genchi.com/
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: Genchi Software Inc. provides a SaaS platform that enables engineering leaders to predict which projects will miss their deadlines. By collecting anonymous confidence votes from team members directly in Slack, Genchi aggregates real-time risk signals and presents them in an intuitive dashboard. The service helps organizations proactively address delivery risks, improve transparency, and reduce costly overruns. It offers integrations with Atlassian tools, AI assistants, and supports free trials for small teams.
image: https://www.genchi.com/assets/Home/genchi-og-1200x630.png
layout: provider
modified: '2026-11-09'
name: Genchi Software Inc.
nav: Providers
network: true
overview: 'Genchi Software Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Deadline Prediction, Slack Integration, and Engineering Tools.


  Genchi Software Inc.''s developer surface includes pricing, getting-started guide, and 9 more developer resources.'
plans:
- name: Genchi Software Inc. Plans Pricing
  plan_count: 3
  slug: genchi-com-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genchi-com/genchi-com-2026-12-08T211544.png
security:
- kind: domain-security
  name: Genchi Software Inc. Domain Security
  slug: genchi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genchi-com
tags:
- Deadline Prediction
- Slack Integration
- Engineering Tools
website: https://genchi.com/
---
