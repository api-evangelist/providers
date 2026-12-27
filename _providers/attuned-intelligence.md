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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.attuned-intelligence.com/
- group: company
  title: ''
  type: Blog
  url: https://www.attuned-intelligence.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.attuned-intelligence.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.attuned-intelligence.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.attuned-intelligence.com/terms-and-conditions
- group: company
  title: ''
  type: Careers
  url: https://www.attuned-intelligence.com/careers
- group: agent
  href: https://artifacts.apis.io/attuned-intelligence/mcp/attuned-intelligence-mcp.yml
  title: Attuned Intelligence Site MCP (Wix)
  type: MCPServer
  url: mcp/attuned-intelligence-mcp.yml
- group: agent
  href: https://artifacts.apis.io/attuned-intelligence/llms/attuned-intelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/attuned-intelligence-llms.txt
- group: design
  href: https://artifacts.apis.io/attuned-intelligence/conformance/attuned-intelligence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attuned-intelligence-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.attuned-intelligence.com/
- group: auth
  href: https://artifacts.apis.io/attuned-intelligence/security/attuned-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attuned-intelligence-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/attuned-intelligence/terms/attuned-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/attuned-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/attuned-intelligence/privacy/attuned-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/attuned-intelligence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/attuned-intelligence/compliance/attuned-intelligence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/attuned-intelligence-compliance.yml
- group: other
  href: https://artifacts.apis.io/attuned-intelligence/eligibility/attuned-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/attuned-intelligence-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/attuned-intelligence/data-license/attuned-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/attuned-intelligence-data-license.yml
created: '2026-07-17'
description: Attuned Intelligence is a healthcare voice AI company that automates hospital and community health center call centers with supervised, EHR-integrated Voice AI Agents. Its agents answer every patient call instantly and in the caller's language, resolve needs end-to-end (appointment booking, medication refills, triage routing), and provide real-time human oversight with transcripts and reporting so automation stays safe and auditable. Founded in 2024 by leaders from DeepMind, Google Health, AssemblyAI, and DocuSign, the company emerged from stealth in October 2025 with $13M in funding backed by Threshold Ventures, and serves customers including Cambridge Health Alliance and Lowell Community Health Center. The platform is SOC 2 and HIPAA compliant. Attuned publishes no first-party developer/product API; its Wix-hosted marketing site exposes a generic hosted Site MCP endpoint for agentic access to public site content and business details.
image: https://static.wixstatic.com/media/99000f_690ca5256d704e37a71772baed21a4b6~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.attuned-intelligence.com over HTTP; 7 tools listed.
  name: Attuned Intelligence Site MCP (Wix)
  slug: attuned-intelligence-site
modified: '2026-07-18'
name: Attuned Intelligence
nav: Providers
network: true
overview: 'Attuned Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Voice AI, and Call Center Automation.


  Attuned Intelligence''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 17.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.21
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/attuned-intelligence/attuned-intelligence-2026-07-25T201641.png
security:
- kind: domain-security
  name: Attuned Intelligence Domain Security
  slug: attuned-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: attuned-intelligence
tags:
- Company
- Artificial Intelligence
- Healthcare
- Voice AI
- Call Center Automation
- EHR Integration
- Conversational AI
- HIPAA
website: https://www.attuned-intelligence.com/
---
