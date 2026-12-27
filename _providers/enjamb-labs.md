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
    mcp_server: verified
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.enjamb.ai
- group: company
  title: ''
  type: Blog
  url: https://www.enjamb.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enjamb.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.enjamb.ai
- group: start
  title: ''
  type: Login
  url: https://app.enjamb.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enjamb.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enjamb.ai/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.enjamb.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enjamb/
- group: auth
  href: https://artifacts.apis.io/enjamb-labs/security/enjamb-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enjamb-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/enjamb-labs/terms/enjamb-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enjamb-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enjamb-labs/privacy/enjamb-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enjamb-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enjamb-labs/eligibility/enjamb-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enjamb-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enjamb-labs/ai-preferences/enjamb-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enjamb-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/enjamb-labs/data-license/enjamb-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enjamb-labs-data-license.yml
created: '2026-07-17'
description: Enjamb Labs builds an AI-agent platform for pharmaceutical drug development. Its browser-based "integrated research environment" runs specialized agents across the full R&D lifecycle -- clinical evidence synthesis, trial design and statistical programming, and regulatory submission preparation -- while connecting to the systems pharma teams already use (Benchling, Veeva, Medidata, SAS) so no data migration is required. The workspace bundles Word/Excel/PowerPoint editors, Python and R compute environments, and 100+ scientific integrations, and emphasizes auditability, traceability, and human review, keeping each output attached to its sources, files, code, and decisions. Backed by Y Combinator and Founders, Inc., Enjamb reports early usage across major pharmaceutical companies including Johnson & Johnson, Merck, AbbVie, Bristol Myers Squibb, and Sanofi.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enjamb-labs.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.enjamb.ai over HTTP.
  name: Enjamb Labs MCP Server
  slug: enjamb-labs
modified: '2026-07-19'
name: Enjamb Labs
nav: Providers
network: true
overview: 'Enjamb Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Pharmaceuticals, and Drug Development.


  Enjamb Labs'' developer surface includes engineering blog, pricing, signup flow, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enjamb-labs/enjamb-labs-2026-07-25T213404.png
security:
- kind: domain-security
  name: Enjamb Labs Domain Security
  slug: enjamb-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enjamb-labs
tags:
- Company
- Artificial Intelligence
- AI Agents
- Pharmaceuticals
- Drug Development
- Clinical Research
- Regulatory
- Life Sciences
website: https://www.enjamb.ai
---
