---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/emote/llms/emote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emote-llms.txt
- group: agent
  href: https://artifacts.apis.io/emote/mcp/emote-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emote-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emote/well-known/emote-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emote-well-known.yml
- group: other
  href: https://artifacts.apis.io/emote/hosts/emote-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emote-hosts.yml
- group: build
  href: https://artifacts.apis.io/emote/integrations/emote-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/emote-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/emote/vendors/emote-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emote-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emote/security/emote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emotenow.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emotenow.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.emotenow.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.emotenow.com/emote-connect-accountrequest
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emotenow.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emotenow.com/privacy-policy
created: '2026-12-15'
description: Emote (emotenow.com) is a Y Combinator-backed education technology company whose platform lets school staff monitor and measure school climate and student social-emotional health in real time. Its Emote Connect product enables student emotional check-ins and proactive connections between students and educators, with SEL data insights and reports that help schools personalize and evaluate interventions. Schools can request a demo or apply to pilot the service. No public developer API is documented on the site.
image: https://static.wixstatic.com/media/97b1d3_a4b503111ff64c00a0aebb0da52ef716~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP endpoint advertised in the "AI Agent Access" section of www.emotenow.com/llms.txt. The site runs on Wix, and the server is the Wix-provided "Site Visitor Assistant" for that site. Emote did
  name: Emote site MCP server (Wix Site MCP)
  slug: emote-site-mcp-server-wix-site-mcp
modified: '2026-12-15'
name: Emote
nav: Providers
network: true
overview: 'Emote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12 Schools, and Social Emotional Learning.


  Emote''s developer surface includes pricing, support, signup flow, and 10 more developer resources.'
plans:
- name: Emote Plans Pricing
  plan_count: 0
  slug: emote-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Emote Rate Limits
  slug: emote-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    base: 15.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.4
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emote Domain Security
  slug: emote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emote
tags:
- Company
- Education
- EdTech
- K-12 Schools
- Social Emotional Learning
- Student Wellbeing
- Mental Health
website: https://www.emotenow.com/
---
