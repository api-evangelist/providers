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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GetVocal Agentic Access
  operation_count: 3
  slug: getvocal-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://www.getvocal.ai
  baseurl_source: spec
  description: The Contact API from GetVocal — 1 operation(s) for contact.
  name: GetVocal Contact API
  slug: getvocal-contact-api
- baseURL: https://www.getvocal.ai
  baseurl_source: spec
  description: The Llms.txt API from GetVocal — 1 operation(s) for llms.txt.
  name: GetVocal Llms.txt API
  slug: getvocal-llms-txt-api
- baseURL: https://www.getvocal.ai
  baseurl_source: spec
  conformant_ops: 0
  description: The .well Known API from GetVocal — 1 operation(s) for .well known.
  name: GetVocal .well Known API
  slug: getvocal-well-known-api
artifact_total: 13
collections:
- collection_type: open
  name: GetVocal Agent Contact API
  slug: open-getvocal-contact-api
- collection_type: open
  name: GetVocal Agent Contact Llms.txt API
  slug: open-getvocal-llms-txt-api
- collection_type: open
  name: GetVocal Agent Contact .well Known API
  slug: open-getvocal-well-known-api
common:
- group: other
  href: https://artifacts.apis.io/getvocal/overlays/getvocal-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getvocal-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getvocal/mcp/getvocal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getvocal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getvocal/llms/getvocal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getvocal-llms.txt
- group: agent
  href: https://artifacts.apis.io/getvocal/well-known/getvocal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getvocal-well-known.yml
- group: agent
  href: https://artifacts.apis.io/getvocal/agentic-access/getvocal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getvocal-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/getvocal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getvocal/conventions/getvocal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getvocal-conventions.yml
- group: design
  href: https://artifacts.apis.io/getvocal/conformance/getvocal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getvocal-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getvocal.ai/
- group: auth
  href: https://artifacts.apis.io/getvocal/security/getvocal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getvocal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getvocal/security/getvocal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getvocal-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.getvocal.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.getvocal.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getvocal
- group: start
  title: ''
  type: SignUp
  url: https://www.getvocal.ai/contact/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getvocal.ai/legal-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getvocal.ai/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.getvocal.ai/
- group: other
  href: https://artifacts.apis.io/getvocal/privacy/getvocal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getvocal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getvocal/compliance/getvocal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/getvocal-compliance.yml
- group: other
  href: https://artifacts.apis.io/getvocal/eligibility/getvocal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getvocal-eligibility.yml
created: '2026-07-17'
description: GetVocal builds AI voice and chat agents for regulated, high-volume customer operations. Its agents resolve customer conversations end to end while staying inside a business's own rules, with human-in-the-loop approval on high-stakes actions such as large transactions, high-value returns and sensitive data. Products include Agent Builder, Control Tower and a Hybrid Workplace Platform, serving telecom, financial services, retail and e-commerce, BPO, healthcare and hospitality across 100+ languages. GetVocal ships an agent-native surface — a public OpenAPI, an llms.txt guidance file, an ai-plugin manifest and a WebMCP tool server — with on-premises, self-hosted, EU-hosted or hybrid deployment. Backed by Creandum and Speedinvest.
image: https://www.getvocal.ai/getvocal-logo.svg
layout: provider
mcp_servers:
- description: 'GetVocal exposes its site as callable tools for AI agents. Tools are registered in-page via WebMCP (navigator.modelContext); the manifest is published at /.well-known/mcp.json and referenced from the '
  name: GetVocal MCP Server
  slug: getvocal
modified: '2026-07-19'
name: GetVocal
nav: Providers
network: true
overview: 'GetVocal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Contact API, Llms.txt API, and .well Known API. Tagged areas include Company, Artificial Intelligence, Voice AI, Conversational AI, and Customer Experience.


  The GetVocal catalog on APIs.io includes 1 Spectral governance ruleset.


  GetVocal''s developer surface includes documentation, engineering blog, signup flow, and 18 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: GetVocal API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: getvocal-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 17.9
      score: 22.0
      weight: 0.15
    base: 36.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.18
  coverage:
    artifact_dirs: 24
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 56.3
    developer_ergonomics: 13.4
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/getvocal/getvocal-2026-07-25T215750.png
security:
- kind: domain-security
  name: GetVocal Domain Security
  slug: getvocal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GetVocal Trust Center
  slug: getvocal-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 2
skills:
- name: Book a GetVocal demo
  slug: getvocal-book-demo
  url: https://artifacts.apis.io/getvocal/skills/getvocal-book-demo.md
- name: Discover GetVocal for AI agents
  slug: getvocal-discover
  url: https://artifacts.apis.io/getvocal/skills/getvocal-discover.md
slug: getvocal
tags:
- Company
- Artificial Intelligence
- Voice AI
- Conversational AI
- Customer Experience
- AI Agents
- Contact Center
- Agent Governance
- MCP
- Agent-Native
website: https://www.getvocal.ai/
---
