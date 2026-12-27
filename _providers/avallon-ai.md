---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 1
apis:
- description: 'Avallon''s integrations page advertises a REST API, an MCP connection and webhooks ("API and webhooks for your developers", "Connects to the AI tools you already use") alongside claim-system, CRM, IVR '
  name: Avallon API
  slug: avallon-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/avallon-ai/well-known/avallon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avallon-ai-well-known.yml
- group: build
  href: https://artifacts.apis.io/avallon-ai/integrations/avallon-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/avallon-ai-integration-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.avallon.ai/
- group: design
  href: https://artifacts.apis.io/avallon-ai/lifecycle/avallon-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avallon-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avallon-ai/conformance/avallon-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avallon-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/avallon-ai/llms/avallon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avallon-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/avallon-ai/hosts/avallon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avallon-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/avallon-ai/vendors/avallon-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avallon-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.avallon.ai/
- group: company
  title: ''
  type: Website
  url: https://www.avallon.ai/
- group: auth
  href: https://artifacts.apis.io/avallon-ai/security/avallon-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/avallon-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/avallon-ai/security/avallon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avallon-ai-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.avallon.ai/about
- group: build
  title: ''
  type: Integrations
  url: https://www.avallon.ai/platform/integrations
- group: auth
  title: ''
  type: Security
  url: https://www.avallon.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.avallon.ai/
- group: company
  title: ''
  type: Careers
  url: https://www.avallon.ai/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avallon.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avallon.ai/privacy
- group: other
  title: ''
  type: Imprint
  url: https://www.avallon.ai/imprint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avallon
- group: other
  title: ''
  type: X
  url: https://x.com/AvallonAI
created: '2026-12-09'
description: Avallon (Avallon Labs, Inc., also known as Avallon AI) builds AI agents for insurance claims. Its platform handles claims calls, emails and documents for insurance carriers and third-party administrators (TPAs), covering first notice of loss, document intelligence, omnichannel agents, memory and human oversight, with every action cited and adjusters kept in charge. It integrates with claims systems such as Guidewire, Duck Creek and Salesforce. Backed by Y Combinator and Frontline Ventures, Avallon is headquartered in New York City.
image: https://cdn.sanity.io/images/irtl20qt/production/9a213fabf38932bdc5e14be33eb0a4a07a4671f2-1200x630.png?w=1200&h=630&fit=max&auto=format
layout: provider
modified: '2026-12-09'
name: Avallon
nav: Providers
network: true
overview: 'Avallon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Insurance, and Insurance Claims.


  Avallon''s developer surface includes documentation and 21 more developer resources.'
plans:
- name: Avallon Plans Pricing
  plan_count: 0
  slug: avallon-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Avallon Rate Limits
  slug: avallon-ai-rate-limits
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 16.6
      score: 23.4
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Avallon Domain Security
  slug: avallon-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Avallon Trust Center
  slug: avallon-ai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: avallon-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Insurance
- Insurance Claims
- Insurtech
- Automation
website: https://www.avallon.ai/
---
