---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://nomadhomes.co/'', ''status'': 301, ''note'': ''declared website redirects to https://www.getremy.ai/ — a different registrable domain (nomadhomes.co -> getremy.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.getremy.ai/blog
- group: company
  title: ''
  type: Website
  url: https://nomadhomes.co/
- group: company
  title: RemyAI (current)
  type: Website
  url: https://www.getremy.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nomadhomes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getremy.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getremy.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@getremy.ai
- group: agent
  href: https://artifacts.apis.io/nomad-homes/well-known/nomad-homes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nomad-homes-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nomad-homes/llms/nomad-homes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomad-homes-llms.txt
- group: auth
  href: https://artifacts.apis.io/nomad-homes/security/nomad-homes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomad-homes-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nomad-homes/terms/nomad-homes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nomad-homes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nomad-homes/privacy/nomad-homes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nomad-homes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nomad-homes/eligibility/nomad-homes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nomad-homes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nomad-homes/ai-preferences/nomad-homes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nomad-homes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nomad-homes/data-license/nomad-homes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nomad-homes-data-license.yml
created: '2026-07-17'
description: Nomad Homes is a Partech-backed proptech company originally launched as a real-estate marketplace. It has since rebranded and pivoted to RemyAI (getremy.ai) — "the 24/7 intelligent assistant for real estate agents." RemyAI listens to agents' calls and texts, transcribes and summarizes them, auto-creates follow-up tasks and reminders, organizes buyer/seller contacts, and manages voicemail across iOS, Android, and desktop. The company's original domain nomadhomes.co now 301-redirects to getremy.ai. RemyAI publishes a public /.well-known/ai-plugin.json and an llms.txt describing the product, but it exposes NO public developer API, SDK, OpenAPI, or developer portal (its ai-plugin manifest explicitly declares api.type=none and auth.type=none).
image: https://www.getremy.ai/remy_logo.png
layout: provider
modified: '2026-10-06'
name: Nomad Homes
nav: Providers
network: true
overview: 'Nomad Homes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Real Estate, PropTech, and Artificial Intelligence.


  Nomad Homes'' developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nomad-homes/nomad-homes-2026-08-07T185443.png
security:
- kind: domain-security
  name: Nomad Homes Domain Security
  slug: nomad-homes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nomad-homes
tags:
- Company
- Marketplace
- Real Estate
- PropTech
- Artificial Intelligence
- AI Assistant
- Productivity
website: https://nomadhomes.co/
---
