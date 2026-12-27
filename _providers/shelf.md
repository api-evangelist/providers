---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Shelf REST API enables developers to programmatically interact with the Shelf knowledge management platform. Access, search, create, and manage knowledge articles, gems (curated content), decision
  name: Shelf REST API
  slug: shelf-rest-api
- description: The Shelf Content Intelligence API provides AI-powered knowledge retrieval, semantic search, and content quality analysis capabilities. Enables applications to query Shelf's knowledge base with natura
  name: Shelf Content Intelligence API
  slug: shelf-content-intelligence-api
- description: 'Shelf Webhooks enable real-time event notifications when knowledge content is created, updated, archived, or reviewed. Supports integration with external workflow automation tools, content management '
  name: Shelf Webhooks
  slug: shelf-webhooks
artifact_total: 32
common:
- group: commercial
  href: https://artifacts.apis.io/shelf/plans/shelf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shelf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shelf/rate-limits/shelf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shelf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shelf/finops/shelf-finops.yml
  title: ''
  type: FinOps
  url: finops/shelf-finops.yml
- group: auth
  href: https://artifacts.apis.io/shelf/security/shelf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shelf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shelf.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shelf.io/technology/
- group: docs
  title: ''
  type: Documentation
  url: https://help.shelf.io/technical-guidelines-10162c4f
- group: build
  title: ''
  type: Integrations
  url: https://shelf.io/integrations/
- group: build
  title: ''
  type: Integrations
  url: https://shelf.io/partners/integrations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shelfio
- group: other
  title: ''
  type: API Tracker
  url: https://apitracker.io/a/shelf-io
- group: agent
  title: ''
  type: LlmsText
  url: https://help.shelf.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://shelf.io/blog/
created: '2025-01-01'
description: Shelf.io is the first knowledge automation platform and next-generation AI agentic platform for knowledge management. The platform serves as a knowledge hub for brands with contact centers and large customer bases, enabling organizations to manage, improve, and deploy unstructured knowledge for accurate AI-generated answers and self-service experiences. Shelf provides developer-friendly REST APIs, SDKs (Python and JavaScript), webhooks, and 100+ integrations with platforms including Salesforce, Zendesk, ServiceNow, and Microsoft Teams. The platform offers Content Connectors, Decision Trees, multilingual support for 100+ languages, and analytics dashboards.
features:
- description: Programmatic access to all Shelf knowledge resources via REST API with regional endpoints for US, Canada, and Europe.
  name: REST API Access
- description: AI-powered semantic search and knowledge retrieval for building intelligent knowledge experiences.
  name: Content Intelligence API
- description: Secure API access via token-based authentication with standard and full admin access levels.
  name: API Token Authentication
- description: Real-time event notifications for knowledge content lifecycle events.
  name: Webhooks
- description: Official Python SDK for integrating Shelf knowledge management into Python applications.
  name: Python SDK
- description: Official JavaScript SDK for integrating Shelf into web and Node.js applications.
  name: JavaScript SDK
- description: Pre-built connectors to sync knowledge from SharePoint, Confluence, Google Drive, Zendesk, and 100+ sources.
  name: Content Connectors
- description: Interactive decision tree builder for guided troubleshooting and self-service content.
  name: Decision Trees
- description: Knowledge management and AI responses in 100+ languages.
  name: Multilingual Support
finops:
- has_sources: false
  method: generated
  name: Shelf.io Finops
  primary_unit: request
  service_category: API
  slug: shelf-finops
  template: true
image: https://shelf.io/wp-content/uploads/2021/07/shelf-logo.svg
integrations:
- description: Sync Shelf knowledge with Salesforce Service Cloud for agent and customer knowledge access.
  name: Salesforce
- description: Embed Shelf knowledge into Zendesk for agent assist and self-service ticket deflection.
  name: Zendesk
- description: Integrate Shelf with ServiceNow for IT service management knowledge automation.
  name: ServiceNow
- description: Surface Shelf knowledge directly within Microsoft Teams for employee self-service.
  name: Microsoft Teams
- description: Integrate Shelf with Genesys contact center platform for agent assist.
  name: Genesys
- description: Content Connector to sync and manage knowledge from Google Drive documents.
  name: Google Drive
- description: Content Connector to sync Confluence wiki content into Shelf knowledge base.
  name: Confluence
json_schemas:
- name: Shelf Gem
  property_count: 14
  slug: shelf-gem
json_structures:
- name: Shelf.io Gem Structure
  property_count: 0
  slug: shelf-gem-structure
jsonld:
- class_count: 4
  name: Shelf Context
  property_count: 23
  slug: shelf-context
layout: provider
modified: '2026-05-02'
name: Shelf.io
nav: Providers
network: true
overview: 'Shelf.io is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Contact Center, Knowledge Management, Software-as-a-Service, and Search.


  The Shelf.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shelf.io''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Shelf.io Plans Pricing
  plan_count: 3
  slug: shelf-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Shelf.io Rate Limits
  slug: shelf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shelf.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: shelf-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 22.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 22.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shelf/shelf-2026-06-20T193852.png
security:
- kind: domain-security
  name: Shelf.io Domain Security
  slug: shelf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shelf
tags:
- Artificial Intelligence
- Contact Center
- Knowledge Management
- Software-as-a-Service
- Search
use_cases:
- description: Equip contact center agents with instant access to accurate, up-to-date knowledge during customer interactions.
  name: Contact Center Knowledge
- description: Ground AI chatbots and virtual assistants with verified organizational knowledge via the Content Intelligence API.
  name: AI Chatbot Grounding
- description: Build customer self-service portals backed by Shelf's knowledge base and semantic search.
  name: Self-Service Portal
- description: Automate knowledge curation, quality checks, and content lifecycle management via APIs.
  name: Knowledge Automation
- description: Integrate Shelf search into enterprise portals for unified access to distributed knowledge.
  name: Enterprise Search
website: https://shelf.io
---
