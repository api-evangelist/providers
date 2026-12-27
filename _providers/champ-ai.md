---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/champ-ai/plans/champ-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/champ-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.champ.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.champ.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.champ.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.champ.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.champ.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.champ.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.champ.ai/security
- group: auth
  href: https://artifacts.apis.io/champ-ai/security/champ-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/champ-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/champ-ai/security/champ-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/champ-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/champ-ai/security/champ-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/champ-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/champ-ai/terms/champ-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/champ-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/champ-ai/privacy/champ-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/champ-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/champ-ai/compliance/champ-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/champ-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/champ-ai/eligibility/champ-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/champ-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/champ-ai/ai-preferences/champ-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/champ-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/champ-ai/data-license/champ-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/champ-ai-data-license.yml
created: '2026-07-17'
description: Champ AI is an AI operations platform that automates complex, multi-step enterprise back-office workflows through autonomous agents that browse, read, call, and act on behalf of operations teams. Positioned as an AI-native replacement for traditional business process outsourcing (BPO), Champ combines browser automation across legacy portals and internal tools, document intelligence, outbound voice AI, and SOP-to-agent conversion with process mining and more than 100 integrations. The platform targets regulated, operations-heavy verticals such as healthcare and professional employer organizations (PEO), claiming 95%+ accuracy on complex standard operating procedures and 4-10x ROI on operational spend. Founded by Jagannath Putrevu, Ted Cheng, and Peter Lin (early Instacart operators), Champ AI emerged from stealth in May 2026 with an $8.5M seed round led by Redpoint Ventures with participation from defy.vc and SV Angel. This profile was surfaced as a Redpoint Ventures portfolio
  company and enriched from the company's public website; Champ AI does not currently publish a public developer API, SDKs, or API documentation.
image: https://champ.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at api.champ.ai over HTTP.
  name: Champ Ai MCP Server
  slug: champ-ai
modified: '2026-07-18'
name: Champ Ai
nav: Providers
network: true
overview: 'Champ Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Business Process Outsourcing.


  Champ Ai''s developer surface includes engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Champ Ai Plans Pricing
  plan_count: 3
  slug: champ-ai-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 24.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.21
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 25.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/champ-ai/champ-ai-2026-07-25T205030.png
security:
- kind: domain-security
  name: Champ Ai Domain Security
  slug: champ-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Champ Ai Vulnerability Disclosure
  slug: champ-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Champ Ai Trust Center
  slug: champ-ai-trust-center
  summary_line: SOC 2 Type II, HIPAA, CCPA
slug: champ-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Business Process Outsourcing
- Workflow Automation
- Document Intelligence
- Voice AI
- Healthcare
website: https://www.champ.ai/
---
