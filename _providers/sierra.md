---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.1
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Sierra Agent OS is the enterprise platform for building, deploying, and operating customer-facing AI agents. It includes Agent Studio, Ghostwriter, Insights, the Agent Data Platform, Voice Agents, and
  name: Sierra Agent OS
  slug: agent-os
artifact_total: 29
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sierra.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sierra.ai/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://sierra.ai/responsible-disclosure
- group: agent
  href: https://artifacts.apis.io/sierra/mcp/sierra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sierra-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sierra/well-known/sierra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sierra-security.txt
- group: auth
  href: https://artifacts.apis.io/sierra/well-known/sierra-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sierra-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/sierra/well-known/sierra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sierra-well-known.yml
- group: other
  href: https://artifacts.apis.io/sierra/hosts/sierra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sierra-hosts.yml
- group: build
  href: https://artifacts.apis.io/sierra/integrations/sierra-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sierra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sierra/vendors/sierra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sierra-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sierra.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://sierra.ai/industries/media
- group: commercial
  href: https://artifacts.apis.io/sierra/plans/sierra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sierra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sierra/rate-limits/sierra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sierra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sierra/finops/sierra-finops.yml
  title: ''
  type: FinOps
  url: finops/sierra-finops.yml
- group: auth
  href: https://artifacts.apis.io/sierra/security/sierra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sierra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sierra/security/sierra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sierra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sierra/security/sierra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sierra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sierra.ai
- group: company
  title: ''
  type: Blog
  url: https://sierra.ai/blog
- group: other
  title: ''
  type: Customers
  url: https://sierra.ai/customers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sierra-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sierra-ai
- group: start
  title: ''
  type: Login
  url: https://app.sierra.ai
- group: other
  title: ''
  type: Customers
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: start
  title: ''
  type: Portal
  url: https://sierra.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sierra.ai
- group: other
  title: ''
  type: Resources
  url: https://sierra.ai/resources
- group: company
  title: ''
  type: Careers
  url: https://sierra.ai/careers
- group: other
  title: ''
  type: X
  url: https://twitter.com/sierraplatform
coverage:
  checked: '2026-12-11'
  detail: Documentation site https://docs.sierra.ai returns a JavaScript challenge preventing machine-readable access.
  evidence:
  - status: 403
    url: https://docs.sierra.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Sierra is an enterprise conversational AI platform co-founded by Bret Taylor that builds and operates customer-facing AI agents across chat, SMS, WhatsApp, email, voice, and ChatGPT. Its Agent OS includes Agent Studio for building agents, Ghostwriter for agent generation from SOPs and transcripts, Insights for analytics, an Agent Data Platform for personalization, Voice Agents, and Live Assist for human handoff. Sierra is enterprise sales-led with no self-serve public developer API; integrations and Agent SDK access are provisioned through customer engagements.
features:
- description: Dashboard for building, configuring, optimizing, and managing customer-facing AI agents.
  name: Agent Studio
- description: Agent-building agent that generates production-ready agents from SOPs, transcripts, or plain English descriptions.
  name: Ghostwriter
- description: Analytics suite covering conversation Explorer, proactive Monitors, multivariate Experiments, and tool-call Observability.
  name: Insights
- description: Integrates customer context, conversation history, and data warehouses for personalization.
  name: Agent Data Platform
- description: AI agents deployable across voice, chat, SMS, WhatsApp, email, and ChatGPT channels.
  name: Voice Agents
- description: Seamless escalation and human-in-the-loop handoff from AI agents to live customer service reps.
  name: Live Assist
finops:
- has_sources: false
  method: generated
  name: Sierra Finops
  primary_unit: ''
  service_category: API
  slug: sierra-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sierra.png
integrations:
- description: Data connectivity and infrastructure partner.
  name: Google Cloud
- description: Data warehouse and ML platform connector for agent context.
  name: Databricks
- description: Data warehouse connector for the Agent Data Platform.
  name: Snowflake
- description: Real-time data and cache integration.
  name: Redis
- description: Cloud infrastructure and data connector.
  name: AWS
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sierra.ai over HTTP.
  name: Sierra MCP Server
  slug: sierra
modified: '2026-08-08'
name: Sierra
nav: Providers
network: true
overview: 'Sierra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, Artificial Intelligence, Chat, Conversational AI, and Customer Experience.


  Sierra''s developer surface includes engineering blog, developer portal, documentation, and 26 more developer resources.'
plans:
- name: Sierra Plans Pricing
  plan_count: 1
  slug: sierra-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Sierra Rate Limits
  slug: sierra-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 17.9
      score: 15.5
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.86
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 17.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sierra/sierra-2026-06-20T193901.png
security:
- kind: domain-security
  name: Sierra Domain Security
  slug: sierra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sierra Vulnerability Disclosure
  slug: sierra-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Sierra Trust Center
  slug: sierra-trust-center
  summary_line: PCI DSS
slug: sierra
solutions:
- description: Vertical solution for banks, fintechs, and lenders with compliance tooling and case templates.
  name: Financial Services
- description: HIPAA-aligned deployments for payers, providers, and digital health.
  name: Healthcare
- description: Carrier-grade agents for plan changes, troubleshooting, and retention.
  name: Telecommunications
- description: Subscription lifecycle and content support.
  name: Media and Subscriptions
- description: Booking, itinerary changes, and concierge experiences (Woodside Collection).
  name: Travel and Hospitality
- description: Pre-purchase, post-purchase, and loyalty agents.
  name: Retail
- description: Developer tools and SaaS support workflows.
  name: Technology
tags:
- Agents
- Artificial Intelligence
- Chat
- Conversational AI
- Customer Experience
- Customer Service
- Enterprise
- Voice
use_cases:
- description: Resolve customer support inquiries autonomously across channels.
  name: Customer Service Automation
- description: Replace traditional IVR with natural conversational voice agents.
  name: Voice IVR Replacement
- description: Reduce subscription cancellations through proactive agent engagement.
  name: Subscription Retention
website: https://sierra.ai
---
