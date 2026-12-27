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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/notable/rate-limits/notable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notable-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.notablehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.notablehealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notablehealth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.notablehealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.notablehealth.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/notable/security/notable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/notable-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.notablehealth.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.notablehealth.com/
- group: auth
  href: https://artifacts.apis.io/notable/security/notable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/notable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/notable/security/notable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notable-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.notablehealth.com/contact
- group: agent
  href: https://artifacts.apis.io/notable/llms/notable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notable-llms.txt
- group: design
  href: https://artifacts.apis.io/notable/conformance/notable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notable-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/notable/plans/notable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notable-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/notable/lifecycle/notable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/notable-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/notable/privacy/notable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/notable-privacy-policy.yml
coverage:
  checked: '2026-08-15'
  detail: Notable's only developer documentation host, docs.notablehealth.com, 307-redirects every path — including /openapi.json, /docs.json, /llms.txt and /api-reference — to https://app.notablehealth.com/mintlify/sso, which then 302s to the Notable staff application login, so the Mintlify API reference is readable only by authenticated customers.
  evidence:
  - status: 307
    url: https://docs.notablehealth.com/openapi.json
  - status: 302
    url: https://app.notablehealth.com/mintlify/sso?redirect=%2F
  - status: 404
    url: https://api.notablehealth.com/openapi.json
  - status: 200
    url: https://www.notablehealth.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Notable is an intelligent-automation company purpose-built for healthcare, applying AI agents to administrative and operational workflows across patient access, revenue cycle management, care operations, and contact-center automation. Its platform pairs a library of prebuilt AI Agents with Flow Builder, a low-code interface for designing, training, and deploying automations, Sidekick, a human-in-the-loop AI co-pilot for clinically complex work such as prior authorization, and Flow AI, a conversational assistant for workflow builders. Integration runs bi-directionally against Epic, Oracle Health/Cerner, MEDITECH, athenahealth and eClinicalWorks over a mix of FHIR APIs, HL7 interfaces, RPA and third-party APIs. Notable reports deployment at 12,000+ sites of care serving 38M+ patients, with customers including Intermountain Health, MUSC Health, CommonSpirit Health and CityMD, and is backed by ICONIQ Growth, Greylock, F-Prime, Oak HC/FT, Maverick Ventures and 8VC. Notable publishes
  no public API contract; its developer documentation sits behind customer SSO. This profile is enriched from the company's public trust, security, and llms.txt surfaces.
image: https://cdn.prod.website-files.com/628b58b14c93b9187d929a89/67b78b8f557320958bb3f989_notable_logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.notablehealth.com over HTTP.
  name: Notable MCP Server
  slug: notable
modified: '2026-08-15'
name: Notable
nav: Providers
network: true
overview: 'Notable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Application, Healthcare, Artificial Intelligence, and Automation.


  Notable''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: Notable Plans Pricing
  plan_count: 0
  slug: notable-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Notable Rate Limits
  slug: notable-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 12.1
      score: 22.8
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.68
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 14.3
  previous_composite: 19.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/notable/notable-2026-08-07T185548.png
security:
- kind: domain-security
  name: Notable Domain Security
  slug: notable-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Notable Vulnerability Disclosure
  slug: notable-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Notable Trust Center
  slug: notable-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, PCI DSS, HITRUST
slug: notable
tags:
- Company
- Application
- Healthcare
- Artificial Intelligence
- Automation
- Revenue Cycle
- Patient Access
- Agents
- Prior Authorization
- EHR Integration
- FHIR
- Contact Center
- Care Operations
website: https://www.notablehealth.com/
---
