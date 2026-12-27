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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 4.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/medvelle-ai/mcp/medvelle-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/medvelle-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/medvelle-ai/hosts/medvelle-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medvelle-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/medvelle-ai/security/medvelle-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medvelle-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medvelle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.medvelle.com/insights
- group: start
  title: ''
  type: GettingStarted
  url: https://www.medvelle.com/why-medvelle
- group: operate
  title: ''
  type: Support
  url: https://www.medvelle.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.medvelle.com/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medvelle.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medvelle.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/medvelle-ai/terms/medvelle-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medvelle-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medvelle-ai/privacy/medvelle-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medvelle-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medvelle-ai/eligibility/medvelle-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medvelle-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/medvelle-ai/data-license/medvelle-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medvelle-ai-data-license.yml
created: '2026-10-21'
description: Medvelle AI provides AI‑powered inventory management and procurement solutions for aesthetic and spa clinics. Their platform automates ordering, compares suppliers, forecasts demand, and offers finance, analytics, and supplier management tools, helping clinics save time and reduce costs while focusing on patient care. The company emphasizes a proprietary procurement process and AI-driven insights to maximize profit for healthcare providers.
image: https://framerusercontent.com/images/9L6S49J3x7kS2C4LK0tHrPFxIGU.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.medvelle.com.
  name: Medvelle AI MCP Server
  slug: medvelle-ai-mcp-yml
modified: '2026-10-21'
name: Medvelle AI
nav: Providers
network: true
overview: 'Medvelle AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Inventory, Aesthetic Clinics, and Healthcare.


  Medvelle AI''s developer surface includes documentation, getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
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
screenshot: https://apis.io/screenshots/medvelle-ai/medvelle-ai-2026-11-03T135429.png
security:
- kind: domain-security
  name: Medvelle AI Domain Security
  slug: medvelle-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medvelle-ai
tags:
- Company
- Artificial Intelligence
- Inventory
- Aesthetic Clinics
- Healthcare
website: https://www.medvelle.com/
---
