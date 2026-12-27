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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/assis/llms/assis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assis-llms.txt
- group: other
  href: https://artifacts.apis.io/assis/hosts/assis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assis-hosts.yml
- group: build
  href: https://artifacts.apis.io/assis/integrations/assis-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/assis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/assis/vendors/assis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/assis/security/assis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assis.co/
- group: start
  title: ''
  type: Login
  url: https://app.assis.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assis.co/legal/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assis.co/legal/politica-de-privacidade
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assis-app/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@app-assis
created: '2026-12-09'
description: 'Assis (assis.co, operated by NBT Tecnologia Ltda., CNPJ 46.829.971/0001-40, Brazil) is an AI assistant platform for investment advisors ("assessores de investimentos"). It organizes the work around each client meeting: preparing the meeting agenda, summarizing meetings from Google Meet transcripts, keeping the CRM up to date, creating follow-up tasks and drafting client messages that the advisor reviews before sending. It integrates with Gmail, Outlook, Google Calendar, Google Meet, Google Drive, Microsoft Teams, WhatsApp, HubSpot, RD Station and Salesforce, and also offers financial planning features. The company was surfaced via the API Evangelist harvest backlog (vc-portfolio, backed by Costanoa Ventures).'
image: https://assis.co/images/investimentos/assessoria-investimentos-super-humanos-colete.jpg
layout: provider
modified: '2026-12-09'
name: Assis
nav: Providers
network: true
overview: 'Assis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Wealth Management, Investment Advisory, and CRM.


  Assis'' developer surface includes YouTube channel and 10 more developer resources.'
plans:
- name: Assis Plans Pricing
  plan_count: 0
  slug: assis-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Assis Rate Limits
  slug: assis-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Assis Domain Security
  slug: assis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: assis
tags:
- Company
- Artificial Intelligence
- Wealth Management
- Investment Advisory
- CRM
- Financial Planning
- Productivity
- Brazil
website: https://assis.co/
---
