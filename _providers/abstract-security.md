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
- group: company
  title: ''
  type: Website
  url: https://www.abstract.security/
- group: company
  title: ''
  type: Blog
  url: https://www.abstract.security/abstract-canvas
- group: operate
  title: ''
  type: Support
  url: https://www.abstract.security/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.abstract.security/get-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abstract.security/policies/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abstract.security/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AbstractSecurity
- group: build
  title: ''
  type: Integrations
  url: https://www.abstract.security/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abstractsecurity
- group: agent
  href: https://artifacts.apis.io/abstract-security/llms/abstract-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abstract-security-llms.txt
- group: auth
  href: https://artifacts.apis.io/abstract-security/security/abstract-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abstract-security-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/abstract-security/plans/abstract-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abstract-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abstract-security/rate-limits/abstract-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abstract-security-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/abstract-security/lifecycle/abstract-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abstract-security-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/abstract-security/terms/abstract-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abstract-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abstract-security/privacy/abstract-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abstract-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abstract-security/eligibility/abstract-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abstract-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abstract-security/ai-preferences/abstract-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abstract-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/abstract-security/data-license/abstract-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abstract-security-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: Abstract Security serves no developer portal or API reference at all — /docs, /developers, /api, /api-docs and /openapi.json every one 404 on www.abstract.security, the 348-URL sitemap contains no developer page, and the site navigation has no Developers section — while the API host named in the company's own TLS certificate (api.abstract.security, seen in Certificate Transparency) publishes no public DNS record, so the only route to the platform is the demo request form at /get-a-demo that routes to sales.
  evidence:
  - status: 404
    url: https://www.abstract.security/developers
  - status: 404
    url: https://www.abstract.security/openapi.json
  - status: 200
    url: https://www.abstract.security/get-a-demo
  - status: 200
    url: https://www.abstract.security/llms.txt
  reason: sales-gate
  state: gated
created: '2026-09-06'
description: Abstract Security is a security data platform and AI-powered composable SIEM founded in 2023 by Colby DeRodeff and Aaron Shelmire. Its streaming-first architecture ingests security telemetry from cloud, SaaS, endpoint and on-prem sources, then filters, normalizes, enriches and routes it in real time to SIEMs, data lakes and low-cost archives. The platform separates high-value detection data from long-term compliance retention so teams can cut SIEM ingest cost without losing visibility. Named components include Collection (the security data control plane), Detection Fabric, AI-Enabled SecOps, Retention, and the Abstract Intel Gallery (AIG) for operationalizing threat intelligence. The company publishes a catalog of roughly 230 source, destination and action integrations covering AWS, Microsoft Sentinel, CrowdStrike, Splunk, Google SecOps, Palo Alto Cortex XSIAM, SentinelOne, Elastic and Netskope, and its threat research group (ASTRO) publishes open YARA rulesets on GitHub. Abstract
  Security has raised roughly $28.5M from Munich Re Ventures, Crosslink Capital, Rally Ventures and Liquid 2 Ventures. As of this profiling pass the company operates no public developer portal, publishes no API reference or machine-readable contract, and routes platform access through a sales/demo motion.
image: https://cdn.prod.website-files.com/69847dcdf15f603ba59220d8/6a28780d0e4dcdad57e2b620_abstract-logo.png
layout: provider
modified: '2026-09-06'
name: Abstract Security
nav: Providers
network: true
overview: 'Abstract Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Cybersecurity, SIEM, Security Data Pipeline, and Threat Detection.


  Abstract Security''s developer surface includes engineering blog, support, signup flow, and 16 more developer resources.'
plans:
- name: Abstract Security Plans Pricing
  plan_count: 0
  slug: abstract-security-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Abstract Security Rate Limits
  slug: abstract-security-rate-limits
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.42
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abstract-security/abstract-security-2026-10-11T092450.png
security:
- kind: domain-security
  name: Abstract Security Domain Security
  slug: abstract-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abstract-security
tags:
- Security
- Cybersecurity
- SIEM
- Security Data Pipeline
- Threat Detection
- Security Operations
- Log Management
- Data Streaming
- Observability
- Threat Intelligence
- Cloud Security
- AI Security
- Detection Engineering
- Data Routing
- Compliance Retention
website: https://www.abstract.security/
---
