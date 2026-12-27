---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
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
api_count: 1
apis:
- description: API reference not publicly documented; no machine-readable contract discovered.
  name: AI Interview Agents API
  slug: ai-interview-agents-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/aiinterviewagents-com/plans/aiinterviewagents-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiinterviewagents-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.aiinterviewagents.com/security
- group: agent
  href: https://artifacts.apis.io/aiinterviewagents-com/llms/aiinterviewagents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiinterviewagents-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aiinterviewagents-com/hosts/aiinterviewagents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiinterviewagents-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.aiinterviewagents.com/security
- group: other
  title: ''
  type: Leadership
  url: https://www.aiinterviewagents.com/interview-questions/leadership
- group: auth
  href: https://artifacts.apis.io/aiinterviewagents-com/security/aiinterviewagents-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aiinterviewagents-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aiinterviewagents-com/security/aiinterviewagents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiinterviewagents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aiinterviewagents.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aiinterviewagents.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aiinterviewagents.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aiinterviewagents.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.aiinterviewagents.com/blog
- group: commercial
  href: https://artifacts.apis.io/aiinterviewagents-com/terms/aiinterviewagents-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiinterviewagents-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiinterviewagents-com/privacy/aiinterviewagents-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiinterviewagents-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiinterviewagents-com/eligibility/aiinterviewagents-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiinterviewagents-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aiinterviewagents-com/data-license/aiinterviewagents-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiinterviewagents-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 200
    url: https://www.aiinterviewagents.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AI Interview Agents provides AI-powered interview tools for recruiters and small agencies, including AI interviewers, video interview software, resume screening, candidate location checks, and career page builders. Their platform helps automate applicant qualification, interview highlights, and resume analysis, offering free and paid plans for scaling hiring needs.
image: https://www.aiinterviewagents.com/og-image.jpg
layout: provider
modified: '2026-11-01'
name: AI Interview Agents
nav: Providers
network: true
overview: 'AI Interview Agents is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Interviews, Recruiter Tools, Candidate Screening, and Video Interview.


  AI Interview Agents'' developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: AI Interview Agents Plans Pricing
  plan_count: 2
  slug: aiinterviewagents-com-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 21.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.9
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 21.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiinterviewagents-com/aiinterviewagents-com-2026-12-08T092146.png
security:
- kind: domain-security
  name: AI Interview Agents Domain Security
  slug: aiinterviewagents-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AI Interview Agents Trust Center
  slug: aiinterviewagents-com-trust-center
  summary_line: trust center published
slug: aiinterviewagents-com
tags:
- AI Interviews
- Recruiter Tools
- Candidate Screening
- Video Interview
website: https://www.aiinterviewagents.com/
---
