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
- group: other
  href: https://artifacts.apis.io/akkari/hosts/akkari-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akkari-hosts.yml
- group: build
  href: https://artifacts.apis.io/akkari/integrations/akkari-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/akkari-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/akkari/vendors/akkari-vendors.yml
  title: ''
  type: Vendors
  url: vendors/akkari-vendors.yml
- group: auth
  href: https://artifacts.apis.io/akkari/security/akkari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akkari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://akkari.io/
- group: start
  title: ''
  type: Login
  url: https://app.akkari.io/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://akkari.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akkari.io/privacy.html
- group: commercial
  href: https://artifacts.apis.io/akkari/terms/akkari-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akkari-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akkari/privacy/akkari-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akkari-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/akkari/eligibility/akkari-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/akkari-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/akkari/ai-preferences/akkari-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/akkari-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/akkari/data-license/akkari-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/akkari-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Akkari provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://akkari.io
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Akkari is an autonomous customer operations platform that runs the operational work across the entire customer lifecycle — from the first sales call through onboarding, success, and expansion. It captures every commitment, issue, request, and opportunity surfaced across customer channels like Slack, Discord, email, calls, and meetings, then executes the actual work to close each loop: drafting follow-ups, converting bug reports into tickets, scheduling meetings, and flagging expansion signals. Built for AI-native startups by 2x Y Combinator founders (OrderAhead, acquired by Square; and BLADE), Akkari integrates with tools including Slack, Linear, GitHub, Gmail, and PostHog.'
image: https://akkari.io/favicon-192x192.png
layout: provider
modified: '2026-07-17'
name: Akkari
nav: Providers
network: true
overview: Akkari is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Operations, Customer Success, Artificial Intelligence, and Automation.
random_paper: 27
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.43
  coverage:
    artifact_dirs: 18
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akkari/akkari-2026-07-25T195511.png
security:
- kind: domain-security
  name: Akkari Domain Security
  slug: akkari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: akkari
tags:
- Company
- Customer Operations
- Customer Success
- Artificial Intelligence
- Automation
- Workflow Automation
- Software-as-a-Service
- Y Combinator
- AI Agents
website: https://akkari.io/
---
