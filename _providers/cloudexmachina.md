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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/cloudexmachina/security/cloudexmachina-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudexmachina-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cloudexmachina/security/cloudexmachina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudexmachina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudexmachina.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudexmachina.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudexmachina.io/#getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.cloudexmachina.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cloudexmachina.io/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cxmlabs/
- group: start
  title: ''
  type: Login
  url: https://app.cloudexmachina.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudexmachina.io/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudexmachina.io/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cloudexmachina.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudexmachina/
- group: other
  title: ''
  type: Product
  url: https://www.cloudexmachina.io/product
- group: build
  href: https://artifacts.apis.io/cloudexmachina/packages/cloudexmachina-packages.yml
  title: ''
  type: Packages
  url: packages/cloudexmachina-packages.yml
- group: auth
  href: https://artifacts.apis.io/cloudexmachina/authentication/cloudexmachina-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudexmachina-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudexmachina/conformance/cloudexmachina-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudexmachina-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloudexmachina/lifecycle/cloudexmachina-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudexmachina-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/cloudexmachina/plans/cloudexmachina-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudexmachina-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudexmachina/rate-limits/cloudexmachina-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudexmachina-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/cloudexmachina/llms/cloudexmachina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudexmachina-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloudexmachina/terms/cloudexmachina-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudexmachina-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudexmachina/privacy/cloudexmachina-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudexmachina-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudexmachina/compliance/cloudexmachina-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cloudexmachina-compliance.yml
- group: docs
  href: https://artifacts.apis.io/cloudexmachina/ai-preferences/cloudexmachina-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudexmachina-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudexmachina/data-license/cloudexmachina-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudexmachina-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Cloud ex Machina is a real software company that ships a per-tenant SaaS product (Dex) and genuinely maintains public Docusaurus documentation, but it operates no developer program at all — no API reference among the 23 pages in its docs sitemap, no api.cloudexmachina.io host in DNS, no MCP server, no agent card, and no client SDK in any language registry; its only developer-facing distributables are AWS onboarding IaC (a Terraform Registry module at v0.6.0, a CloudFormation template, and a GitHub Action).
  evidence:
  - status: 200
    url: https://docs.cloudexmachina.io/sitemap.xml
  - status: 0
    url: https://api.cloudexmachina.io/openapi.json
  - status: 200
    url: https://app.cloudexmachina.io/openapi.json
  - status: 404
    url: https://www.cloudexmachina.io/.well-known/agent-card.json
  - status: 200
    url: https://registry.terraform.io/v1/modules/cxmlabs/cxm-integration/aws
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: Cloud ex Machina (CxM) builds Dex, an agentic AI teammate for cloud cost and governance management. Dex continuously maps AWS, Azure, GCP and Kubernetes estates read-only and agentless, infers resource ownership by keeping the cloud connected to the organization's people and code, investigates cost and governance findings, and delivers review-ready remediation — pull requests, scripts and CLI instructions — to the engineers who can act, inside the tools they already use. The platform integrates with GitHub, GitLab, Jira, Linear, Notion, ServiceNow, Slack and Microsoft Teams, ingests non-cloud AI spend from Anthropic, and runs as a per-tenant SaaS with SAML 2.0 SSO. Cloud ex Machina publishes no public REST API or machine-readable specification; its developer-facing surface is cloud onboarding distributed as a Terraform Registry module, a CloudFormation template and a GitHub Action.
image: https://www.cloudexmachina.io/hubfs/cxm_logo.svg
layout: provider
modified: '2026-08-17'
name: Cloud Ex Machina
nav: Providers
network: true
overview: 'Cloud Ex Machina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Cloud, FinOps, and Cloud Cost Optimization.


  Cloud Ex Machina''s developer surface includes documentation, getting-started guide, engineering blog, authentication, and 22 more developer resources.'
plans:
- name: Cloud Ex Machina Plans Pricing
  plan_count: 0
  slug: cloudexmachina-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Cloud Ex Machina Rate Limits
  slug: cloudexmachina-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 21.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudexmachina/cloudexmachina-2026-09-02T145312.png
security:
- kind: authentication
  name: Cloud Ex Machina Authentication
  slug: cloudexmachina-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloud Ex Machina Domain Security
  slug: cloudexmachina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cloud Ex Machina Trust Center
  slug: cloudexmachina-trust-center
  summary_line: SOC 2, GDPR
slug: cloudexmachina
tags:
- Company
- Infrastructure
- Cloud
- FinOps
- Cloud Cost Optimization
- Cloud Governance
- AI Agents
- Cloud Management
- Terraform
- Kubernetes
website: https://www.cloudexmachina.io/
---
