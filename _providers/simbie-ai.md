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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.simbie.ai/trust-center-3-0/
- group: design
  href: https://artifacts.apis.io/simbie-ai/conformance/simbie-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simbie-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simbie-ai/llms/simbie-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simbie-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/simbie-ai/well-known/simbie-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simbie-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/simbie-ai/hosts/simbie-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simbie-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/simbie-ai/integrations/simbie-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simbie-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simbie-ai/vendors/simbie-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simbie-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/simbie-ai/security/simbie-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simbie-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/simbie-ai/security/simbie-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simbie-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simbie.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.simbie.ai/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simbie.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simbie.ai/terms-and-conditions/
- group: build
  title: ''
  type: Integrations
  url: https://www.simbie.ai/integrations/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.simbie.ai/privacy-policy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.simbie.ai/privacy-policy/
- group: other
  title: ''
  type: DataResidency
  url: https://www.simbie.ai/trust-center-3-0/
coverage:
  checked: '2026-12-23'
  detail: www.simbie.ai is a WordPress marketing site for Simbie's voice-AI medical staff with no developer docs, API reference, SDKs or published contract (its Yoast llms.txt and sitemaps list only marketing pages and blog posts); the only machine surface is an undocumented, OAuth-gated WordPress MCP endpoint advertised in the site's oauth-protected-resource document.
  evidence:
  - status: 200
    url: https://www.simbie.ai/
  - status: 200
    url: https://www.simbie.ai/llms.txt
  - status: 200
    url: https://www.simbie.ai/page-sitemap.xml
  - status: 401
    url: https://www.simbie.ai/wp-json/mcp/mcp-oauth-server
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Simbie AI provides voice AI agents for healthcare practices that handle patient registration, scheduling, refills, education, pre‑visit intake, inbound and outbound calls, EMR interactions, and chart documentation. The agents integrate with existing practice systems and operate 24/7 to automate routine patient communication tasks. Pricing is based on utilization, so practices pay only for the value added. The service is described as secure and HIPAA‑compliant.
image: https://www.simbie.ai/wp-content/uploads/2025/05/Simbie-AI-Weblink-Preview-Image-for-Facebook.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.simbie.ai requiring OAuth.
  name: Simbie AI website MCP endpoint
  slug: simbie-ai-website-mcp-endpoint
modified: '2026-12-23'
name: Simbie AI
nav: Providers
network: true
overview: 'Simbie AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI medical staff, Voice AI, Patient Registration, Scheduling, and EMR Integration.


  Simbie AI''s developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: Simbie AI Plans Pricing
  plan_count: 0
  slug: simbie-ai-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.36
      facet: regulatory
      mean: 12.1
      score: 27.8
      weight: 0.15
    base: 14.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simbie AI Domain Security
  slug: simbie-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Simbie AI Trust Center
  slug: simbie-ai-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: simbie-ai
tags:
- AI medical staff
- Voice AI
- Patient Registration
- Scheduling
- EMR Integration
website: https://www.simbie.ai/
---
