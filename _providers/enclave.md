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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/enclave/security/enclave-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enclave-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://enclave.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/enclave/security/enclave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enclave-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/enclave/well-known/enclave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enclave-well-known.yml
- group: auth
  href: https://artifacts.apis.io/enclave/well-known/enclave-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enclave-security.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.enclave.ai
- group: company
  title: ''
  type: Blog
  url: https://enclave.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://enclave.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enclave.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enclave.ai/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://enclave.ai
- group: commercial
  href: https://artifacts.apis.io/enclave/terms/enclave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enclave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enclave/privacy/enclave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enclave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enclave/compliance/enclave-compliance.yml
  title: ''
  type: Attestations
  url: compliance/enclave-compliance.yml
- group: other
  href: https://artifacts.apis.io/enclave/eligibility/enclave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enclave-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enclave/ai-preferences/enclave-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enclave-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/enclave/data-license/enclave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enclave-data-license.yml
created: '2026-07-17'
description: Enclave (enclave.ai) is an AI-powered application and cloud security platform that operates as an "agentic security engineer." It continuously builds a living model of an organization's attack surface across services and cloud providers, then autonomously triages and investigates vulnerability findings against known CVEs to determine real-world exploitability and reachability. Rather than flooding teams with signature-based noise, Enclave traces data flows to confirm whether a CVE is actually reachable, surfaces cross-service exploits that traditional scanners miss, and routes prioritized remediation plans with proof to the owning teams. Founded by veterans from Stripe, Box, VMware, Salesforce, and Yelp, the company is backed by 8VC and Marc Benioff. Added to the API Evangelist network and enriched from the company's public web surface; no public developer API is currently published.
image: https://enclave.ai/img/redesign/footer/logo-wordmark.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.enclave.ai over HTTP.
  name: Enclave MCP Server
  slug: enclave
modified: '2026-07-19'
name: Enclave
nav: Providers
network: true
overview: 'Enclave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, Cloud Security, and Vulnerability Management.


  Enclave''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.19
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
    operational_transparency: 4.8
  previous_composite: 16.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enclave/enclave-2026-07-25T213259.png
security:
- kind: domain-security
  name: Enclave Domain Security
  slug: enclave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Enclave Vulnerability Disclosure
  slug: enclave-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: enclave
tags:
- Company
- Security
- Application Security
- Cloud Security
- Vulnerability Management
- Artificial Intelligence
- AI Agents
- CVE
- DevSecOps
website: https://enclave.ai
---
