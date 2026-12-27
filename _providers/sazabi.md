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
- group: auth
  href: https://artifacts.apis.io/sazabi/security/sazabi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sazabi-domain-security.yml
- group: company
  title: Sazabi Website
  type: Website
  url: https://www.sazabi.com/
- group: docs
  title: Sazabi Documentation
  type: Documentation
  url: https://docs.sazabi.com/
- group: company
  title: Sazabi Blog
  type: Blog
  url: https://www.sazabi.com/blog
- group: start
  title: Request Access
  type: SignUp
  url: https://sazabi.com
- group: start
  title: Sazabi App
  type: Login
  url: https://app.sazabi.com
- group: operate
  title: Contact Sazabi
  type: Support
  url: https://www.sazabi.com/?contact=true
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.sazabi.com/legal/terms-of-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.sazabi.com/legal/privacy-policy
- group: commercial
  title: Data Processing Addendum
  type: DataProcessingAgreement
  url: https://www.sazabi.com/legal/data-processing-addendum
- group: agent
  href: https://artifacts.apis.io/sazabi/mcp/sazabi-mcp.yml
  title: Sazabi MCP Server
  type: MCPServer
  url: mcp/sazabi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sazabi/llms/sazabi-llms.txt
  title: Sazabi llms.txt
  type: LLMsTxt
  url: llms/sazabi-llms.txt
- group: auth
  href: https://artifacts.apis.io/sazabi/security/sazabi-domain-security.yml
  title: Domain Security Probe
  type: DomainSecurity
  url: security/sazabi-domain-security.yml
- group: company
  title: Sazabi on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/sazabi
- group: company
  title: Sazabi on X
  type: Twitter
  url: https://x.com/sazabi
- group: commercial
  href: https://artifacts.apis.io/sazabi/terms/sazabi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sazabi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sazabi/privacy/sazabi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sazabi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sazabi/eligibility/sazabi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sazabi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sazabi/ai-preferences/sazabi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sazabi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sazabi/data-license/sazabi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sazabi-data-license.yml
created: '2026-07-17'
description: Sazabi is an AI-native observability platform that helps engineering teams find and fix production issues faster. Autonomous agents watch application logs (stdout/stderr) to detect anomalies, unfamiliar errors, traffic spikes, and failed deployments without traditional dashboards, then deliver contextual, root-cause alerts into Slack and Microsoft Teams. Engineers investigate in natural language by mentioning the Sazabi agent, and the platform can hand off context to coding agents such as Claude, Cursor, and Codex or open pull requests to remediate. Sazabi instruments 35+ hosting providers with no code changes and exposes a hosted Sazabi MCP server so agents can query logs, inspect issues and projects, and discover Sazabi tools. Founded by Sherwood Callaway; part of the Y Combinator P26 (Spring 2026) batch; backed by an $8M seed round led by J2 Ventures, Village Global, and Y Combinator, with an open beta.
image: https://sazabi.com/opengraph-image.png
layout: provider
mcp_servers:
- description: The Sazabi MCP server lets agents (e.g. Slackbot, the Sazabi Slack app, and the Microsoft Teams agent) discover and use Sazabi observability tools to investigate production issues in natural language.
  name: Sazabi MCP Server
  slug: sazabi
modified: '2026-07-21'
name: Sazabi
nav: Providers
network: true
overview: 'Sazabi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Monitoring, Artificial Intelligence, and Agents.


  Sazabi''s developer surface includes documentation, engineering blog, signup flow, support, and 16 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.37
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 16.3
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 16.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sazabi/sazabi-2026-09-02T154503.png
security:
- kind: domain-security
  name: Sazabi Domain Security
  slug: sazabi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sazabi
tags:
- Company
- Observability
- Monitoring
- Artificial Intelligence
- Agents
- MCP
- DevOps
- Incident Response
- Logging
website: https://www.sazabi.com/
---
