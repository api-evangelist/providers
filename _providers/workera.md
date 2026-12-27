---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://skills.workera.ai/api/v1
  baseurl_source: declared
  description: The Audit Events API from Workera — 1 operation(s) for audit events.
  name: Workera Audit Events API
  slug: workera-audit-events-api
- baseURL: https://skills.workera.ai/api/v1
  baseurl_source: declared
  description: The Benchmarks API from Workera — 2 operation(s) for benchmarks.
  name: Workera Benchmarks API
  slug: workera-benchmarks-api
- baseURL: https://skills.workera.ai/api/v1
  baseurl_source: declared
  description: The Capability API from Workera — 3 operation(s) for capability.
  name: Workera Capability API
  slug: workera-capability-api
- baseURL: https://skills.workera.ai/api/v1
  baseurl_source: declared
  description: The Domains API from Workera — 3 operation(s) for domains.
  name: Workera Domains API
  slug: workera-domains-api
- baseURL: https://skills.workera.ai/api/v1
  baseurl_source: declared
  description: The Ping API from Workera — 1 operation(s) for ping.
  name: Workera Ping API
  slug: workera-ping-api
- baseURL: https://skills.workera.ai/api/v1
  baseurl_source: declared
  description: The Programs API from Workera — 2 operation(s) for programs.
  name: Workera Programs API
  slug: workera-programs-api
- baseURL: https://skills.workera.ai/api/v1
  baseurl_source: declared
  description: The Scores API from Workera — 3 operation(s) for scores.
  name: Workera Scores API
  slug: workera-scores-api
- baseURL: https://skills.workera.ai/api/v1
  baseurl_source: declared
  description: The Self Ratings API from Workera — 2 operation(s) for self ratings.
  name: Workera Self Ratings API
  slug: workera-self-ratings-api
artifact_total: 21
asyncapis:
- description: Workera delivers HTTP POST webhooks to a customer-configured endpoint when assessment, program and appeal events occur. Endpoints, event-type subscriptions and the shared signing secret are provisione
  name: Workera Webhooks
  slug: workera-events-asyncapi
common:
- group: operate
  href: https://artifacts.apis.io/workera/rate-limits/workera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workera-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/workera/capabilities/workera-capability-edges.yml
  title: Workera Business Capability Map
  type: CapabilityMap
  url: capabilities/workera-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/workera/overlays/workera-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workera-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/workera/security/workera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workera-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.workera.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.workera.ai/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workera-ai
- group: operate
  title: ''
  type: Support
  url: https://www.workera.ai/resources/faq
- group: start
  title: ''
  type: Login
  url: https://skills.workera.ai/app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workera.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workera.ai/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workera.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.workera.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.workera.ai/legal/responsible-vulnerability-disclosure-program
- group: auth
  title: ''
  type: Compliance
  url: https://www.workera.ai/legal/security
- group: auth
  href: https://artifacts.apis.io/workera/security/workera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workera/security/workera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workera-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/workera/mcp/workera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workera-mcp.yml
- group: agent
  href: https://artifacts.apis.io/workera/well-known/workera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workera-well-known.yml
- group: agent
  href: https://artifacts.apis.io/workera/llms/workera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workera-llms.txt
- group: agent
  href: https://artifacts.apis.io/workera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/workera/plans/workera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workera-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/workera/packages/workera-packages.yml
  title: ''
  type: Packages
  url: packages/workera-packages.yml
- group: commercial
  href: https://artifacts.apis.io/workera/terms/workera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workera/privacy/workera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workera/compliance/workera-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workera-compliance.yml
- group: other
  href: https://artifacts.apis.io/workera/eligibility/workera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workera/ai-preferences/workera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workera-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workera/data-license/workera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workera-data-license.yml
created: '2026-09-04'
description: Workera is an enterprise skills-intelligence platform that measures, verifies and develops workforce capability. Adaptive AI assessments score individuals against a granular skill ontology spanning AI, machine learning, data science, data engineering, cloud, cybersecurity and software engineering, then benchmark those verified scores against role requirements and industry cohorts so L&D leaders, technical leaders and CHROs can plan hiring, upskilling and internal mobility on measured capability rather than self-reported data. The platform integrates with HRIS, ATS, LMS and credentialing systems (Workday, SAP SuccessFactors, Oracle HCM, Greenhouse, Degreed, Udemy, Coursera, LinkedIn Learning, Udacity, O'Reilly, Credly) and exposes a first-party REST API plus an OAuth-protected remote MCP server for programmatic access to capabilities, programs, scores, self-ratings, benchmarks and SIEM-compatible audit events.
finops:
- has_sources: true
  method: derived
  name: Workera Finops
  primary_unit: ''
  service_category: ''
  slug: workera-finops
  template: true
image: https://cdn.prod.website-files.com/68f1fe758b057338579c914a/691af34214ea5b2bbdf49f55_webclip.png
layout: provider
mcp_servers:
- description: Remote MCP server at skills.workera.ai requiring OAuth.
  name: Workera MCP Server
  slug: workera-mcp-server
modified: '2026-09-04'
name: Workera
nav: Providers
network: true
overview: 'Workera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Audit Events API, Benchmarks API, Capability API, and 5 more. Tagged areas include Skills Intelligence, Skills Assessment, Human Resources, Learning and Development, and Talent Management.


  The Workera catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Workera''s developer surface includes engineering blog, support, and 27 more developer resources.'
plans:
- name: Workera Plans Pricing
  plan_count: 0
  slug: workera-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Workera Rate Limits
  slug: workera-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Workera API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 6
  slug: workera-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 18.8
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.84
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 13.6
    contract_quality: 61.4
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 48.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workera/workera-2026-10-11T194747.png
security:
- kind: authentication
  name: Workera Authentication
  slug: workera-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workera Domain Security
  slug: workera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Workera Vulnerability Disclosure
  slug: workera-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Workera Trust Center
  slug: workera-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 42001, SOC 2 Type II, GDPR
skill_count: 3
skills:
- name: workera-export-workforce-skill-profile
  slug: workera-export-workforce-skill-profile
  url: https://artifacts.apis.io/workera/skills/workera-export-workforce-skill-profile.md
- name: workera-pull-audit-events-to-siem
  slug: workera-pull-audit-events-to-siem
  url: https://artifacts.apis.io/workera/skills/workera-pull-audit-events-to-siem.md
- name: workera-stream-assessment-events
  slug: workera-stream-assessment-events
  url: https://artifacts.apis.io/workera/skills/workera-stream-assessment-events.md
slug: workera
tags:
- Skills Intelligence
- Skills Assessment
- Human Resources
- Learning and Development
- Talent Management
- Workforce Analytics
- Artificial Intelligence
- Benchmarking
- Enterprise Software
- MCP
- Company
website: https://www.workera.ai/
---
