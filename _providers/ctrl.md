---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ctrl/security/ctrl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctrl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getctrl.co
- group: company
  title: ''
  type: Blog
  url: https://www.getctrl.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getctrl.co/pricing
- group: commercial
  href: https://artifacts.apis.io/ctrl/plans/ctrl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ctrl-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/ctrl/packages/ctrl-packages.yml
  title: ''
  type: Packages
  url: packages/ctrl-packages.yml
- group: design
  href: https://artifacts.apis.io/ctrl/lifecycle/ctrl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ctrl-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ctrl/llms/ctrl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctrl-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getctrl.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getctrl.co/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ctrl/terms/ctrl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ctrl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ctrl/privacy/ctrl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ctrl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ctrl/eligibility/ctrl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ctrl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ctrl/ai-preferences/ctrl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ctrl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ctrl/data-license/ctrl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ctrl-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Ctrl was absorbed into Sana Labs on 2024-10-30; the marketing site is now a live archive whose own homepage answers 200 with a 404 body, api.getctrl.co has never resolved, and the former application host app.getctrl.co has been taken over by an unrelated Indonesian gambling portal.
  evidence:
  - status: 200
    url: https://www.getctrl.co/
  - status: 200
    url: https://app.getctrl.co/
  - status: 404
    url: https://www.getctrl.co/.well-known/agent-card.json
  - status: 404
    url: https://www.getctrl.co/openapi.json
  - status: 404
    url: https://www.getctrl.co/llms.txt
  reason: defunct
  state: none
created: '2026-07-17'
description: Ctrl (Ctrl, Inc., a Delaware corporation) is an AI-powered workspace for revenue and sales teams that consolidates the tools and data a rep needs — CRM, email, calendar, and messaging — into a single actionable view. Founded in 2021 by Omri Sagzan and Aviv Nahum and based in Tel Aviv and London, Ctrl automates the manual work of updating records across apps such as HubSpot, Salesforce, Google Workspace, and Slack, and helps teams codify and replicate their winning sales playbooks. The company raised a $9M seed round led by LocalGlobe and Earlybird in 2023 and was acquired by Sana Labs in October 2024. Ctrl is a UI/workspace product surfaced as an Earlybird portfolio company; it publishes no public developer API, OpenAPI, or SDKs.
image: https://cdn.prod.website-files.com/625d8e920c535704a599b545/62ab32f217ec4d3c47eda994_Screenshot%202022-06-16%20164043.png
layout: provider
modified: '2026-08-13'
name: Ctrl
nav: Providers
network: true
overview: 'Ctrl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Revenue Operations, CRM, and Productivity.


  Ctrl''s developer surface includes engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Ctrl Plans Pricing
  plan_count: 3
  slug: ctrl-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ctrl/ctrl-2026-07-25T210854.png
security:
- kind: domain-security
  name: Ctrl Domain Security
  slug: ctrl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ctrl
tags:
- Company
- Sales
- Revenue Operations
- CRM
- Productivity
- Workspace
- Automation
- Artificial Intelligence
- Software-as-a-Service
website: https://www.getctrl.co
---
