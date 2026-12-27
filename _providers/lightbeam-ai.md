---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.lightbeam.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.lightbeam.ai/resources?type=post
- group: operate
  title: ''
  type: Support
  url: https://www.lightbeam.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lightbeam.ai/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lightbeam.ai/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/lightbeam-ai/security/lightbeam-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lightbeam-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lightbeam-ai/security/lightbeam-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightbeam-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lightbeam-ai/security/lightbeam-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lightbeam-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/lightbeam-ai/well-known/lightbeam-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightbeam-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lightbeam-ai/llms/lightbeam-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightbeam-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lightbeam-ai/terms/lightbeam-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lightbeam-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lightbeam-ai/privacy/lightbeam-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightbeam-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lightbeam-ai/eligibility/lightbeam-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lightbeam-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lightbeam-ai/data-license/lightbeam-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lightbeam-ai-data-license.yml
created: '2026-07-17'
description: Lightbeam is an AI data security and guardrails platform that discovers and classifies sensitive data across cloud, SaaS and on-premises systems, ties that data to identity and access context through its Data Identity Graph, and enforces guardrails on how users, applications, copilots and AI agents reach it. Capabilities span AI security and shadow-AI detection, data security posture management (DSPM), data classification, risk scoring, automated remediation, access governance, privacy operations, data retention, breach and ransomware blast-radius reduction, and user entity behavior analytics. Founded by former Nutanix leaders and backed by Vertex Ventures US, 8VC, Village Global, Monta Vista Capital and Dropbox. Lightbeam sells to the enterprise and publishes no public API - its documentation portal is authentication-gated.
image: https://www.lightbeam.ai/wp-content/uploads/2025/09/lihtbeam-default-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.lightbeam.ai over HTTP.
  name: Lightbeam MCP Server
  slug: lightbeam-ai
modified: '2026-07-19'
name: Lightbeam
nav: Providers
network: true
overview: 'Lightbeam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Data Security, Data Security Posture Management, and Data Classification.


  Lightbeam''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 15.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 17.1
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightbeam-ai/lightbeam-ai-2026-07-25T225105.png
security:
- kind: domain-security
  name: Lightbeam Domain Security
  slug: lightbeam-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lightbeam Vulnerability Disclosure
  slug: lightbeam-ai-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Lightbeam Trust Center
  slug: lightbeam-ai-trust-center
  summary_line: trust center published
slug: lightbeam-ai
tags:
- Company
- Security
- Data Security
- Data Security Posture Management
- Data Classification
- Privacy
- Access Governance
- Artificial Intelligence
- AI Security
- Compliance
- Governance
website: https://www.lightbeam.ai/
---
