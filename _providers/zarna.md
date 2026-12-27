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
    mcp_server: platform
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/zarna/plans/zarna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zarna-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/zarna/security/zarna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zarna-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zarna/security/zarna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zarna-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zarna/security/zarna-trust-center.yml
  title: ''
  type: Compliance
  url: security/zarna-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.zarnaai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zarnaai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zarnaai.com/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zarnaai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zarnaai.com/terms
- group: commercial
  href: https://artifacts.apis.io/zarna/terms/zarna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zarna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zarna/privacy/zarna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zarna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zarna/compliance/zarna-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zarna-compliance.yml
- group: other
  href: https://artifacts.apis.io/zarna/eligibility/zarna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zarna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zarna/ai-preferences/zarna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zarna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zarna/data-license/zarna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zarna-data-license.yml
created: '2026-07-17'
description: Zarna builds autonomous AI associates for private capital firms — private equity, growth equity, private credit, family offices, and investment banks. The platform captures deal information from CIMs, emails, meetings, CRMs, and virtual data rooms into a structured institutional memory, then runs a swarm of specialized agents (Scribe for capture and logging, Memo for screening memos and briefs, Analyst for mandate-fit scoring, and Experts for warm-intro network mapping) that deliver finished work directly into Outlook, Teams, and Slack. Zarna integrates with 30+ deal tools including DealCloud, Affinity, Salesforce, and SharePoint, deploys into VPC or on-premises single-tenant infrastructure, and is SOC 2 Type II certified. A Y Combinator Fall 2025 company founded by an ex-AEA Investors team.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zarna.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.zarnaai.com over HTTP; 3 tools listed.
  name: Zarna MCP Server
  slug: zarna
modified: '2026-07-21'
name: Zarna
nav: Providers
network: true
overview: 'Zarna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Private Equity, and Investment.


  Zarna''s developer surface includes engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Zarna Plans Pricing
  plan_count: 0
  slug: zarna-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zarna/zarna-2026-09-02T171454.png
security:
- kind: domain-security
  name: Zarna Domain Security
  slug: zarna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zarna Trust Center
  slug: zarna-trust-center
  summary_line: SOC 2 Type II
slug: zarna
tags:
- Company
- Artificial Intelligence
- AI Agents
- Private Equity
- Investment
- Financial Services
- Deal Management
website: https://www.zarnaai.com/
---
