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
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/four-leaf-ai/plans/four-leaf-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/four-leaf-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/four-leaf-ai/changelog/four-leaf-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/four-leaf-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/four-leaf-ai/security/four-leaf-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/four-leaf-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/four-leaf-ai/llms/four-leaf-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/four-leaf-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/four-leaf-ai/well-known/four-leaf-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/four-leaf-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/four-leaf-ai/well-known/four-leaf-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/four-leaf-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/four-leaf-ai/hosts/four-leaf-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/four-leaf-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/four-leaf-ai/vendors/four-leaf-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/four-leaf-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://four-leaf.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://four-leaf.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://four-leaf.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://four-leaf.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://four-leaf.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://four-leaf.ai/blog
- group: auth
  href: https://artifacts.apis.io/four-leaf-ai/security/four-leaf-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/four-leaf-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/four-leaf-ai/security/four-leaf-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/four-leaf-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://four-leaf.ai/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known hosts and documentation pages.
  evidence:
  - status: 404
    url: https://four-leaf.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Four-Leaf is an AI-powered job search assistant that helps users prepare for interviews, tailor resumes, write cover letters, and negotiate salaries. It offers voice mock interviews, resume optimization, and career coaching tools, with a free 3‑day trial and a $20/month subscription for full access.
image: https://four-leaf.ai/opengraph-image?9898d172f4b5681c
layout: provider
modified: '2026-11-08'
name: Four-Leaf
nav: Providers
network: true
overview: 'Four-Leaf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI job search, Resume Builder, Mock Interview, cover letter generator, and LinkedIn optimizer.


  Four-Leaf''s developer surface includes changelog, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Four-Leaf Plans Pricing
  plan_count: 3
  slug: four-leaf-ai-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 22.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 24.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/four-leaf-ai/four-leaf-ai-2026-12-08T210621.png
security:
- kind: domain-security
  name: Four-Leaf Domain Security
  slug: four-leaf-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Four-Leaf Vulnerability Disclosure
  slug: four-leaf-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: four-leaf-ai
tags:
- AI job search
- Resume Builder
- Mock Interview
- cover letter generator
- LinkedIn optimizer
- application tracker
website: https://four-leaf.ai/
---
