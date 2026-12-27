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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/standout/security/standout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://standout.work
- group: company
  title: ''
  type: Blog
  url: https://standout.work/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://standout.work/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://standout.work/terms
- group: agent
  href: https://artifacts.apis.io/standout/llms/standout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/standout-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Standout-Work
- group: build
  href: https://artifacts.apis.io/standout/packages/standout-packages.yml
  title: ''
  type: Packages
  url: packages/standout-packages.yml
- group: build
  href: https://artifacts.apis.io/standout/cli/standout-cli.yml
  title: ''
  type: CLI
  url: cli/standout-cli.yml
- group: commercial
  href: https://artifacts.apis.io/standout/terms/standout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/standout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/standout/privacy/standout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/standout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/standout/eligibility/standout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/standout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/standout/ai-preferences/standout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/standout-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/standout/data-license/standout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/standout-data-license.yml
created: '2026-07-17'
description: Standout (standout.work) is an AI talent agent for tech professionals in the United States. Candidates run a CLI (`npx standout`) that assesses how they think, build, and debug to create a living, verified profile of capability rather than a resume. Standout matches candidates to hiring companies and brokers a direct introduction to the founder when a match looks right — no applications and no recruiter middle layer. It is free for candidates; companies pay only on a successful hire. Backed by Y Combinator.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/standout.png
layout: provider
modified: '2026-07-21'
name: Standout
nav: Providers
network: true
overview: 'Standout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Recruiting, Talent, and Job.


  Standout''s developer surface includes engineering blog, CLI, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/standout/standout-2026-09-02T160752.png
security:
- kind: domain-security
  name: Standout Domain Security
  slug: standout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: standout
tags:
- Company
- Hiring
- Recruiting
- Talent
- Job
- AI Agents
- Developer Tools
website: https://standout.work
---
