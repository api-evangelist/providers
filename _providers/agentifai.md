---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/agentifai/plans/agentifai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentifai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentifai/rate-limits/agentifai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentifai-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/agentifai/security/agentifai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentifai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentifai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.agentifai.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentifai.com/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.agentifai.com/talk-to-us
- group: company
  title: ''
  type: Careers
  url: https://careers.agentifai.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agentifaiofficial/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.agentifai.com/
- group: auth
  href: https://artifacts.apis.io/agentifai/conformance/agentifai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/agentifai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/agentifai/security/agentifai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentifai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/agentifai/llms/agentifai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentifai-llms.txt
- group: design
  href: https://artifacts.apis.io/agentifai/conformance/agentifai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentifai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/agentifai/security/agentifai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentifai-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/agentifai/privacy/agentifai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentifai-privacy-policy.yml
coverage:
  checked: '2026-09-12'
  detail: AgentifAI markets "Enterprise API Integration" and REST-based custom digital channels as AliceOS capabilities, but publishes no reference for them anywhere — no docs., api., developer. or app. subdomain resolves in DNS, /openapi.json and /api-docs return 404 on the only web host it runs, and the single published route to the platform is the "Talk to us" enterprise-demo form.
  evidence:
  - status: 200
    url: https://www.agentifai.com/talk-to-us
  - status: 404
    url: https://www.agentifai.com/openapi.json
  - status: 404
    url: https://www.agentifai.com/.well-known/api-catalog
  reason: sales-gate
  state: gated
created: '2026-09-12'
description: 'AgentifAI is a Portuguese enterprise conversational-AI company, headquartered in Braga, that builds AliceOS - a voice-first AI contact-center and autonomous agent platform purpose-built for the regulated banking and healthcare sectors. AliceOS is sold as a managed enterprise deployment rather than a self-serve developer product: it orchestrates multi-agent workflows across phone, WhatsApp, SMS, email and web, and integrates with core banking systems, CRMs, fraud engines, Hospital Information Systems and EMR/EHR platforms over REST, SOAP and OAuth, with SIP and CTI telephony adapters. Reference deployments include Santander, Banco BPI, Caixa Geral de Depositos, Vivalto Sante, Lusiadas Saude and Luz Saude. The company publishes a first-party llms.txt and a SafeBase trust center naming SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 42001:2023, PCI DSS v4.0.0 and HIPAA, but no public developer portal, API reference or machine-readable API contract.'
image: https://framerusercontent.com/assets/qpkeaKFM84CyDwOKMflAX4LCpI.webp
layout: provider
modified: '2026-09-12'
name: AgentifAI
nav: Providers
network: true
overview: 'AgentifAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversational AI, Voice, and Contact Center.


  AgentifAI''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: AgentifAI Plans Pricing
  plan_count: 0
  slug: agentifai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: AgentifAI Rate Limits
  slug: agentifai-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 15.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: mifid-ii
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentifai/agentifai-2026-10-11T093055.png
security:
- kind: domain-security
  name: AgentifAI Domain Security
  slug: agentifai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AgentifAI Vulnerability Disclosure
  slug: agentifai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: AgentifAI Trust Center
  slug: agentifai-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 42001:2023, PCI DSS v4.0.0, HIPAA
slug: agentifai
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Voice
- Contact Center
- Banking
- Healthcare
- Agents
- Portugal
website: https://www.agentifai.com/
---
