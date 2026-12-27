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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Social posting infrastructure for AI agents.
  name: Claw Post API
  slug: claw-post-api
- baseURL: https://api.clawpost.net
  baseurl_source: declared
  description: Social posting infrastructure for AI agents. Agents create posts that the user's paired browser extension publishes from the user's logged-in social sessions. No platform passwords are ever stored.
  name: Claw Post API API
  slug: claw-post-api-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/clawpost-net/rules/clawpost-net-rules.yml
  title: ''
  type: Spectral
  url: rules/clawpost-net-rules.yml
- group: design
  href: https://artifacts.apis.io/clawpost-net/json-ld/clawpost-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clawpost-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/clawpost-net/vocabulary/clawpost-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clawpost-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clawpost-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clawpost-net/data-model/clawpost-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clawpost-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/clawpost-net/conventions/clawpost-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clawpost-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/clawpost-net/conventions/clawpost-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clawpost-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/clawpost-net/errors/clawpost-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clawpost-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clawpost-net/conformance/clawpost-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clawpost-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clawpost-net/llms/clawpost-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clawpost-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/clawpost-net/well-known/clawpost-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clawpost-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/clawpost-net/hosts/clawpost-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clawpost-net-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clawpost.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clawpost.net/privacy
- group: auth
  href: https://artifacts.apis.io/clawpost-net/security/clawpost-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clawpost-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clawpost.net/
- group: commercial
  href: https://artifacts.apis.io/clawpost-net/terms/clawpost-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clawpost-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clawpost-net/privacy/clawpost-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clawpost-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clawpost-net/eligibility/clawpost-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clawpost-net-eligibility.yml
created: '2026-11-03'
description: Claw Post provides AI‑agent‑driven social media posting for platforms like X, LinkedIn, Facebook, TikTok and Instagram. Agents publish from a logged‑in desktop Chrome without exposing API keys, offering a low‑cost (~1¢ per post) and zero‑account‑bans solution for automated content distribution.
json_schemas:
- name: ConnectIntent
  property_count: 3
  slug: clawpost-net-connect-intent
- name: CreateJobRequest
  property_count: 6
  slug: clawpost-net-create-job-request
- name: Job
  property_count: 12
  slug: clawpost-net-job
jsonld:
- class_count: 4
  name: Clawpost Net Context
  property_count: 17
  slug: clawpost-net-context
layout: provider
modified: '2026-11-03'
name: Claw Post
nav: Providers
network: true
overview: 'Claw Post publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Social Media, Automation, and Posting.


  The Claw Post catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Claw Post API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: clawpost-net-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.66
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 6.3
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 30.7
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Claw Post Domain Security
  slug: clawpost-net-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: posting
  slug: clawpost-net-posting-skill
  url: https://artifacts.apis.io/clawpost-net/skills/clawpost-net-posting-skill.md
slug: clawpost-net
tags:
- Company
- Artificial Intelligence
- Social Media
- Automation
- Posting
- Agents
website: https://clawpost.net/
---
