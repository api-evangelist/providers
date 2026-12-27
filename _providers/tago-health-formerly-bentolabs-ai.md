---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tagohealth.com/
- group: agent
  href: https://artifacts.apis.io/tago-health-formerly-bentolabs-ai/llms/tago-health-formerly-bentolabs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tago-health-formerly-bentolabs-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/tago-health-formerly-bentolabs-ai/hosts/tago-health-formerly-bentolabs-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tago-health-formerly-bentolabs-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/tago-health-formerly-bentolabs-ai/integrations/tago-health-formerly-bentolabs-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tago-health-formerly-bentolabs-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tago-health-formerly-bentolabs-ai/vendors/tago-health-formerly-bentolabs-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tago-health-formerly-bentolabs-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tago-health-formerly-bentolabs-ai/security/tago-health-formerly-bentolabs-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tago-health-formerly-bentolabs-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tago-health-formerly-bentolabs-ai/security/tago-health-formerly-bentolabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tago-health-formerly-bentolabs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tagohealth.com
- group: company
  title: ''
  type: Blog
  url: https://tagohealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tagohealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tagohealth.com/terms
- group: start
  title: ''
  type: Login
  url: https://dashboard.tagohealth.com/
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.tagohealth.com/?tab=subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tagohealth.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Tago Health sells a managed AI claims-recovery service through Book a demo; tagohealth.com, its llms.txt and sitemap list no API, docs or developer pages (/docs and /developers 404), and the only other hosts are a customer dashboard login and a JavaScript app shell.
  evidence:
  - status: 200
    url: https://tagohealth.com/llms.txt
  - status: 404
    url: https://tagohealth.com/docs
  - status: 404
    url: https://tagohealth.com/developers
  - status: 200
    url: https://dashboard.tagohealth.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Tago Health (also written TagoHealth, formerly BentoLabs AI) is a brand of BentoLabs AI Inc, backed by Y Combinator and OpenAI. It uses AI agents, including a voice agent that places payer calls, to recover unpaid medical claims: claims with no payer response, denials and appeals, underpayments and aged A/R. Tago works behind a practice''s or billing company''s team inside its existing EHR, practice management system, clearinghouse and payer portals, with human sign-off on judgment calls, and is paid on recovery. It publishes no public API or developer documentation.'
image: https://tagohealth.com/og.png
layout: provider
modified: '2026-12-24'
name: Tago Health
nav: Providers
network: true
overview: 'Tago Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue Cycle, Claims Management, Denial Management, A/R Recovery, and Practice Management Integration.


  Tago Health''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Tago Health Plans Pricing
  plan_count: 0
  slug: tago-health-formerly-bentolabs-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Tago Health Rate Limits
  slug: tago-health-formerly-bentolabs-ai-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tago Health Domain Security
  slug: tago-health-formerly-bentolabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tago Health Trust Center
  slug: tago-health-formerly-bentolabs-ai-trust-center
  summary_line: HIPAA
slug: tago-health-formerly-bentolabs-ai
tags:
- Revenue Cycle
- Claims Management
- Denial Management
- A/R Recovery
- Practice Management Integration
website: https://tagohealth.com
---
