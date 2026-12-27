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
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.akto.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.akto.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.akto.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.akto.io/getting-started/quick-start-with-akto-cloud.md
- group: company
  title: ''
  type: Blog
  url: https://www.akto.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akto-api-security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.akto.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.akto.io/
- group: operate
  title: ''
  type: Support
  url: https://www.akto.io/terms/supportguide
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.akto.io/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.akto.io/terms/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.akto.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/akto-api-security/akto/releases
- group: agent
  href: https://artifacts.apis.io/akto/llms/akto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akto-llms.txt
- group: design
  href: https://artifacts.apis.io/akto/lifecycle/akto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/akto-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/akto/security/akto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/akto/security/akto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/akto-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.akto.io/
- group: other
  href: https://artifacts.apis.io/akto/compliance/akto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/akto-compliance.yml
created: '2026-07-17'
description: Akto is a proactive API security platform that discovers, tests, and protects APIs and AI systems across an organization's infrastructure. Its open-source core (MIT, Java) delivers automated API discovery, API security posture management, and dynamic API security testing (DAST) in CI/CD, backed by a community test library of 1000+ tests covering the OWASP API Security Top 10 and HackerOne top vulnerabilities. Traffic is ingested from eBPF, Kubernetes, API gateways (Envoy, NGINX, Istio, Kong, Apigee, MuleSoft and more), and cloud mirroring, and can be deployed self-hosted in ~60 seconds or as SaaS. Akto has expanded into agentic AI security with Atlas (shadow-AI discovery for employee-facing endpoints) and Argus (governance and red-teaming for homegrown AI, MCP tools, and LLMs), adding runtime guardrails and human-in-the-loop testing. Recognized by Gartner in the API and AI-agent protection markets and backed by Accel.
image: https://www.akto.io/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.akto.io over HTTP.
  name: Akto MCP Server
  slug: akto
modified: '2026-07-17'
name: Akto
nav: Providers
network: true
overview: 'Akto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Security, Security, API Security Testing, and DAST.


  Akto''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, changelog, and 12 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 26.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 58.3
    operational_transparency: 31.0
  previous_composite: 26.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akto/akto-2026-07-25T195533.png
security:
- kind: domain-security
  name: Akto Domain Security
  slug: akto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Akto Trust Center
  slug: akto-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, HIPAA
slug: akto
tags:
- Company
- API Security
- Security
- API Security Testing
- DAST
- API Discovery
- AI Security
- MCP Security
- Open Source
- DevSecOps
- Governance
website: https://www.akto.io/
---
